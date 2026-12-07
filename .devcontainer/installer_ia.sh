#!/usr/bin/env bash
# Installe l'IA gratuite du Sprint 4 dans le Codespace (une seule fois).
# nomic-embed-text : le modèle de sens de la séance 5.2 (274 Mo).
# Lancé automatiquement à la création du Codespace ; on peut aussi le relancer :
#     bash .devcontainer/installer_ia.sh
set -u
# L'installateur d'Ollama a besoin de zstd (absent de l'image Python du Codespace).
if ! command -v zstd >/dev/null; then
  echo "Installation de zstd..."
  sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq zstd > /dev/null 2>&1
fi
if ! command -v ollama >/dev/null; then
  echo "Installation d'Ollama (quelques minutes)..."
  curl -fsSL https://ollama.com/install.sh | sh
fi
(nohup ollama serve > /tmp/ollama.log 2>&1 &)
for i in $(seq 1 30); do curl -s http://127.0.0.1:11434/api/version >/dev/null && break; sleep 1; done
for modele in qwen2.5:1.5b qwen2.5:0.5b nomic-embed-text; do
  echo "Téléchargement du modèle $modele..."
  ollama pull "$modele" > /dev/null 2>&1 || echo "Échec du téléchargement de $modele : relance ce script."
done
ollama list
echo "L'IA du club est prête : python sprint-04/ia_cenit.py"
