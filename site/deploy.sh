#!/bin/sh
# Build the site for GitHub Pages and publish it on the gh-pages branch.
#
#     site/deploy.sh            build, check, commit to gh-pages, push to origin
#
# Pages serves that branch at https://collatz.jtauber.com/, the custom domain named
# in the CNAME file written below; the old address, https://jtauber.github.io/collatz/,
# redirects there. DNS has a CNAME record from collatz.jtauber.com to jtauber.github.io. The build runs
# here, not in GitHub Actions, because it needs the Euleri and Sauvignon
# checkouts beside this repository. The working tree and the current branch are
# not touched: the commit is made with a temporary index.
set -eu

root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
out="$root/site/output"
cd "$root"

uv run site/build.py
# Gemini's checker: links, unrendered maths, superscripts, metadata, repository names
if ! report=$(python3 -I -B site/check.py "$out"); then
    printf '%s\n' "$report"; echo "site check failed: not deploying" >&2; exit 1
fi
printf '%s\n' "$report" | grep '^\['
# Every GitHub file link must exist at the commit it is pinned to
python3 -I -B site/check_refs.py || { echo "pinned file links broken: not deploying" >&2; exit 1; }
touch "$out/.nojekyll"    # serve the files as they are, without Jekyll
echo collatz.jtauber.com > "$out/CNAME"    # the custom domain; Pages reads it from the branch

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
GIT_INDEX_FILE="$tmp/index" GIT_WORK_TREE="$out" git add --all
tree=$(GIT_INDEX_FILE="$tmp/index" git write-tree)

parent=$(git rev-parse --quiet --verify refs/heads/gh-pages || true)
if [ -n "$parent" ] && [ "$(git rev-parse "$parent^{tree}")" = "$tree" ]; then
    echo "gh-pages already has this build"
else
    source=$(git rev-parse --short HEAD)
    git diff --quiet HEAD -- site || source="$source with uncommitted changes"
    commit=$(git commit-tree "$tree" ${parent:+-p "$parent"} -m "Publish site from $source")
    git update-ref refs/heads/gh-pages "$commit"
    echo "gh-pages is now $(git rev-parse --short gh-pages)"
fi
git push origin gh-pages
