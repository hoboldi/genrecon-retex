#!/bin/bash
# One-time SceneSmith download + extraction to HDD. Run from repo root:  mkdir -p logs && sbatch scripts/download_scenesmith.sh
#SBATCH --job-name=dl_scenesmith
#SBATCH --gres=gpu:1
#SBATCH --time=06:00:00
#SBATCH --output=logs/%x_%j.out
set -euo pipefail
source "$HOME/genrecon-retex/.venv/bin/activate"
DEST=${DEST:-/cluster/vc16/$USER/scenesmith}

# Download everything
hf download nepfaff/scenesmith-example-scenes --repo-type dataset --local-dir "$DEST"
cd "$DEST"

# Extract all scenes across all subsets
for subset in Room House NoCritic NotGenerated NoAssetValidation NoSpecializedTools NoObserveScene NoAgentMemory; do
  for f in "$subset"/*.tar; do
    name=$(basename "$f" .tar)
    mkdir -p "$subset/$name" && tar -xf "$f" -C "$subset/$name"
  done
done
