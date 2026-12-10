#!/usr/bin/env bash
# Turn an applied OpenCode spec sync into one pull request: regenerate the SDK with Ferrule (a
# three-way merge that keeps the custom code), verify the public API against the base branch,
# commit everything as one commit on sync/opencode-<version>, and open or update the PR. A PR
# without breaking changes gets auto-merge (rebase), so it lands once the required checks pass;
# a breaking one is labelled `breaking` and left for a maintainer.
#
# The commit subject sets the release bump (scripts/next_version.py): `feat!:` for a breaking
# change, `feat:` for an additive one, `fix:` otherwise. Its body ends with the
# Ferrule-Generated-From trailer the next regeneration merges from.
#
# Run from the SDK checkout, on the base branch, with the sync applied but not committed.
# Env: VERSION (OpenCode version), BASE (branch the PR targets), GH_TOKEN (pushes and the PR),
# FERRULE (ferrule CLI, default `ferrule`), FERRULE_GEN, FERRULE_RUFF, REPORT (verify JSON path),
# DRY_RUN=1 (commit locally, print the push and PR commands instead of running them).
set -euo pipefail

: "${VERSION:?}" "${BASE:?}" "${REPORT:?}"
FERRULE="${FERRULE:-ferrule}"
BRANCH="sync/opencode-$VERSION"
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "::error::bad version $VERSION" >&2; exit 1; }

run() {
  if [[ "${DRY_RUN:-0}" == "1" ]]; then
    printf '+'; printf ' %q' "$@"; printf '\n'
  else
    "$@"
  fi
}

git config user.name >/dev/null || git config user.name "github-actions[bot]"
git config user.email >/dev/null \
  || git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

base="$(git rev-parse HEAD)"
git switch --quiet --force-create "$BRANCH"
spec_changed=false
if [[ -n "$(git status --porcelain)" ]]; then
  spec_changed=true
  git add --all
  git commit --quiet --message "chore(spec): sync with OpenCode $VERSION"
fi

# The generations so far; regenerate commits the next one on top and merges it from the
# trailer of the base branch.
if git rev-parse --verify --quiet refs/remotes/origin/generated >/dev/null; then
  git branch --force generated refs/remotes/origin/generated
fi
status=0
"$FERRULE" regenerate --repo . --spec openapi.json --config stainless.yml || status=$?
if [[ "$status" -eq 1 ]]; then
  conflict="$(git for-each-ref --format='%(refname:short)' 'refs/heads/ferrule/conflict-*' | head -n 1)"
  [[ -n "$conflict" ]] || { echo "::error::ferrule regenerate failed" >&2; exit 1; }
  echo "::error::the regeneration conflicts with custom code; resolve the markers on $BRANCH" >&2
  git switch --quiet --force-create "$BRANCH" "$conflict"
  conflict=true
elif [[ "$status" -ne 0 ]]; then
  exit "$status"
else
  conflict=false
fi

if [[ "$(git rev-parse HEAD)" == "$base" ]]; then
  echo "OpenCode $VERSION: spec and generation already up to date on $BASE"
  exit 0
fi

breaking=0
additive=0
if [[ "$conflict" == "false" ]]; then
  vstatus=0
  "$FERRULE" verify --repo . --against "$base" --new . --json "$REPORT" || vstatus=$?
  if [[ "$vstatus" -gt 1 || ! -s "$REPORT" ]]; then
    echo "::error::ferrule verify failed (exit $vstatus)" >&2
    exit 1
  fi
  breaking="$(jq -r '.breaking_count' "$REPORT")"
  additive="$(jq -r '.additive_count' "$REPORT")"
fi

if [[ "$conflict" == "true" || "$breaking" -gt 0 ]]; then
  type="feat!"
elif [[ "$additive" -gt 0 ]]; then
  type="feat"
else
  type="fix"
fi
if [[ "$spec_changed" == "true" ]]; then
  subject="$type: sync with OpenCode $VERSION"
else
  subject="$type: regenerate with Ferrule"
fi
generation="$(git log --format=%B "$base..HEAD" | sed -n 's/^Ferrule-Generated-From: \([0-9a-f]\{40\}\)$/\1/p' | head -n 1)"
body="Spec exported from @opencode/protocol $VERSION and regenerated with Ferrule. Public API against $BASE: $breaking breaking, $additive additive."
trailer=()
if [[ -n "$generation" ]]; then trailer=(--message "Ferrule-Generated-From: $generation"); fi
if [[ "$conflict" == "false" ]]; then
  git reset --quiet --soft "$base"
  git commit --quiet --message "$subject" --message "$body" ${trailer[@]+"${trailer[@]}"}
fi

pr_body="Automated sync with \`@opencode/protocol@$VERSION\`: the contract, \`openapi.json\`, \`stainless.yml\`, the live job's CLI pin and the Ferrule regeneration, in one commit.

| Public API against \`$BASE\` | Count |
| --- | --- |
| Breaking | $breaking |
| Additive | $additive |
"
if [[ "$conflict" == "true" ]]; then
  pr_body+="
The regeneration conflicts with custom code: resolve the conflict markers on this branch, then squash it into one commit whose subject sets the release bump and whose body keeps the \`Ferrule-Generated-From\` trailer."
elif [[ "$breaking" -gt 0 ]]; then
  pr_body+="
Breaking changes need a maintainer: review them (\`ferrule verify\` lists each), then merge."
  pr_body+="

<details><summary>Breaking changes</summary>

$(jq -r '.breaking[] | "- `\(.path)`: \(.kind)"' "$REPORT" | head -n 200)
</details>"
else
  pr_body+="
No breaking change: this merges itself (rebase) once the required checks pass, and the merge releases to PyPI."
fi

if [[ "${DRY_RUN:-0}" != "1" ]]; then gh auth setup-git; fi
remote_tree="$(git rev-parse --verify --quiet "refs/remotes/origin/$BRANCH^{tree}" || true)"
if [[ "$remote_tree" == "$(git rev-parse 'HEAD^{tree}')" ]]; then
  echo "$BRANCH already holds this content; not pushing"
else
  run git push --force origin "HEAD:refs/heads/$BRANCH"
fi
run git push origin "refs/heads/generated:refs/heads/generated"

for label in sync breaking conflict; do
  run gh label create "$label" --force --color ededed --description "OpenCode sync"
done
labels=(sync)
if [[ "$breaking" -gt 0 ]]; then labels+=(breaking); fi
if [[ "$conflict" == "true" ]]; then labels+=(conflict); fi
existing=""
if [[ "${DRY_RUN:-0}" != "1" ]]; then
  existing="$(gh pr list --head "$BRANCH" --base "$BASE" --state open --json number --jq '.[0].number // empty')"
fi
label_csv="$(IFS=,; echo "${labels[*]}")"
if [[ -n "$existing" ]]; then
  run gh pr edit "$existing" --title "$subject" --body "$pr_body" \
    --remove-label breaking,conflict --add-label "$label_csv"
  pr="$existing"
else
  run gh pr create --base "$BASE" --head "$BRANCH" --title "$subject" --body "$pr_body" --label "$label_csv"
  pr="$BRANCH"
fi

if [[ "$conflict" == "true" ]]; then
  exit 1
elif [[ "$breaking" -gt 0 ]]; then
  run gh pr merge "$pr" --disable-auto || true
  echo "::warning::OpenCode $VERSION breaks $breaking public API names; the PR waits for a maintainer"
else
  run gh pr merge "$pr" --auto --rebase
fi
