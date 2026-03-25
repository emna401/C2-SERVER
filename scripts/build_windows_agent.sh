#!/bin/bash
# scripts/build_windows_agent.sh - Compile l'agent pour Windows

cd ~/c2_project

echo "🔨 Compilation de l'agent Windows..."

# Installer pyinstaller si nécessaire
pip3 install pyinstaller

# Compiler
pyinstaller --onefile --noconsole --name c2_agent.exe agents/windows_agent.py

echo "✅ Agent compilé: dist/c2_agent.exe"
echo "📏 Taille: $(du -h dist/c2_agent.exe | cut -f1)"
