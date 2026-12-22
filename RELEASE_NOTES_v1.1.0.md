# Termina Menu Icons v1.1.0

**PT-BR** | [English](#english)

## Novidades

Esta versão adiciona uma opção de instalação rápida **arrastar e soltar (drop-in)** para quem não quer instalar Python, mantendo o patcher original como alternativa segura.

### Downloads disponíveis

- **`termina-menu-icons-dropin.zip`** — **Instalação rápida (arrastar e soltar):** não requer Python. Extraia sobre a pasta do jogo (a que contém `www`) e aceite substituir o arquivo.
- **`termina-menu-icons.zip`** — **Instalação segura (patcher):** usa `patcher.py` (requer Python 3 + Pillow), verifica os tiles originais do jogo antes de aplicar e cria backup automático (`IconSet.rpgmvp.bak`).

### Avisos importantes (leia antes de instalar o drop-in)

- **Faça backup antes:** antes de extrair o pacote `termina-menu-icons-dropin.zip`, faça uma cópia de segurança de `www/img/system/IconSet.rpgmvp`.
- **Compatibilidade de versão:** o pacote drop-in funciona **apenas** com a versão atual do jogo. Se uma atualização futura alterar o `IconSet`, substituir o arquivo pode apagar ícones novos. Caso isso aconteça, utilize o `termina-menu-icons.zip` (patcher), que valida o arquivo antes de modificar.

---

## English

### What's New

This release adds a quick **drag-and-drop (drop-in)** installation option for players who prefer not to install Python, while keeping the original patcher as the safe option.

### Available Downloads

- **`termina-menu-icons-dropin.zip`** — **Quick install (drag and drop):** no Python required. Extract over your game folder (the one containing `www`) and choose to replace the file.
- **`termina-menu-icons.zip`** — **Safe install (patcher):** uses `patcher.py` (requires Python 3 + Pillow), verifies the original game tiles before patching, and automatically creates a backup (`IconSet.rpgmvp.bak`).

### Important Warnings (read before installing the drop-in)

- **Make a backup first:** before extracting `termina-menu-icons-dropin.zip`, back up your `www/img/system/IconSet.rpgmvp` file.
- **Version compatibility:** the drop-in package works **only** with the current version of the game. If a future update modifies `IconSet`, overwriting the file may lose new icons. In that case, use `termina-menu-icons.zip` (the patcher), which validates the file before making any changes.
