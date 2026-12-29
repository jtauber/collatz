#!/bin/sh
# Build the site for GitHub Pages and publish it on the gh-pages branch.
#
#     site/deploy.sh            build, commit to gh-pages, push to origin
#
# Pages serves that branch at https://jtauber.github.io/collatz/. The build runs
# here, not in GitHub Actions, because it needs the Euleri and Sauvignon
# checkouts beside this repository. The working tree and the current branch are
# not touched: the commit is made with a temporary index.
set -eu

root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
out="$root/site/output"
cd "$root"

uv run site/build.py --url-root /collatz/
touch "$out/.nojekyll"    # serve the files as they are, without Jekyll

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
