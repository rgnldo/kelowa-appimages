#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export GH_REPO=rgnldo/kelowa-appimages
app=${1:?Informe o identificador do aplicativo}
tag=$(jq -er --arg a "$app" '.[$a].tag | select(test("^[a-z0-9][a-z0-9.-]+$"))' catalog.json)
gh release view "$tag" --json isDraft,assets |
  jq -e --arg a "$app" --slurpfile data catalog.json '
    $data[0][$a] as $entry |
    .isDraft and ($entry.official == false) and
    ($entry.sha256 | has($entry.appimage) and has($entry.source) and has("SHA256SUMS")) and
    ((.assets | map({key:.name,value:.digest}) | from_entries) ==
     ($entry.sha256 | with_entries(.value = "sha256:" + .value)))
  '
gh release edit "$tag" --draft=false
