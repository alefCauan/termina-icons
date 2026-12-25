# Termina Menu Icons

![preview](preview.png)

**PT-BR** | [English](#english)

Mod não oficial para **Fear & Hunger 2: Termina** que troca as letras góticas da coluna lateral do menu de party por ícones fáceis de reconhecer (Item, Equip, Synthesis, Skill, Quit, Options).

Há dois estilos: **colorido**, pintado como os itens do jogo, e **preto e branco**, em recortes de papel como as letras originais.

Este repositório e o patcher **não contêm nenhum arquivo do jogo**. Para facilitar, a página de [Releases](https://github.com/alefCauan/termina-icons/releases) também disponibiliza pacotes prontos para extrair (drop-in). É necessário ter o jogo.

## Instalar

### Opção A - Rápida (drop-in)
1. Feche o jogo e **faça um backup** de `www/img/system/IconSet.rpgmvp` antes de continuar.
2. Baixe um dos arquivos na página de [Releases](https://github.com/alefCauan/termina-icons/releases):
   - `termina-menu-icons-dropin-color.zip` (colorido)
   - `termina-menu-icons-dropin-black-and-white.zip` (preto e branco)
3. Extraia sobre a pasta do jogo (a que contém `www`) e aceite substituir o arquivo existente.

> **Aviso:** o drop-in funciona só com a versão atual do jogo. Se uma atualização mexer no `IconSet`, substituir o arquivo pode perder ícones novos — nesse caso, o patcher (Opção B) é a opção indicada.

### Opção B - Segura (patcher)
Confere a versão do jogo antes de alterar e cria um backup automático (`IconSet.rpgmvp.bak`):
1. Instale o [Python 3](https://www.python.org/downloads/) e o Pillow: `pip install pillow`
2. Feche o jogo e baixe este repositório (ou `termina-menu-icons.zip` em [Releases](https://github.com/alefCauan/termina-icons/releases)).
3. Rode: `python3 patcher.py` (colorido) ou `python3 patcher.py --bw` (preto e branco)
   (ele procura o jogo na pasta padrão da Steam; se não achar: `python3 patcher.py "<pasta www do jogo>"`)

## Desinstalar
- **Opção A (drop-in):** restaure o backup de `www/img/system/IconSet.rpgmvp` que você fez antes, ou verifique a integridade dos arquivos na Steam.
- **Opção B (patcher):** rode `python3 patcher.py --restore` (usa o backup `IconSet.rpgmvp.bak`, criado em `www/img/system/`). Verificar a integridade dos arquivos na Steam também restaura o original.

## Observações
- O patcher só mexe nos tiles 1, 2, 3, 4, 6 e 7 do `IconSet`. Se o seu `IconSet` for diferente (outra versão do jogo), nada é alterado.
- Para trocar de estilo ou atualizar da v1, basta rodar o patcher de novo com a opção desejada.
- Atualizações do jogo podem sobrescrever o arquivo; basta rodar o patcher de novo.
- Os ícones são do mesmo tamanho que os originais (32x32), então nenhuma configuração precisa mudar.

---

## English

Unofficial mod for **Fear & Hunger 2: Termina** that replaces the gothic letters in the party menu's side column with icons that are easier to recognise (Item, Equip, Synthesis, Skill, Quit, Options).

There are two styles: **color**, painted like the game's items, and **black and white**, on paper scraps like the original letters.

This repository and the patcher **ship no game files**. For convenience, the [Releases](https://github.com/alefCauan/termina-icons/releases) page also provides ready-to-extract (drop-in) packages. You need to own the game.

### Install

#### Option A - Quick (drop-in)
1. Close the game and **make a backup** of `www/img/system/IconSet.rpgmvp` before proceeding.
2. Download one of these from the [Releases](https://github.com/alefCauan/termina-icons/releases) page:
   - `termina-menu-icons-dropin-color.zip`
   - `termina-menu-icons-dropin-black-and-white.zip`
3. Extract it over the game folder (the one containing `www`) and choose to replace the existing file.

> **Warning:** the drop-in only works with the current game version. If an update changes `IconSet`, replacing the file may lose new icons — in that case, the patcher (Option B) is the recommended option.

#### Option B - Safe (patcher)
Checks the game version before modifying anything and creates an automatic backup (`IconSet.rpgmvp.bak`):
1. Install [Python 3](https://www.python.org/downloads/) and Pillow: `pip install pillow`
2. Close the game and download this repository (or `termina-menu-icons.zip` from [Releases](https://github.com/alefCauan/termina-icons/releases)).
3. Run: `python3 patcher.py` (color) or `python3 patcher.py --bw` (black and white)
   (it looks in the default Steam location; otherwise: `python3 patcher.py "<game www folder>"`)

### Uninstall
- **Option A (drop-in):** restore the backup of `www/img/system/IconSet.rpgmvp` you made beforehand, or verify game file integrity on Steam.
- **Option B (patcher):** run `python3 patcher.py --restore` (uses the `IconSet.rpgmvp.bak` backup created in `www/img/system/`). Verifying game files on Steam also restores the original.

### Notes
- The patcher only touches tiles 1, 2, 3, 4, 6 and 7 of `IconSet`. If your `IconSet` differs (another game version), nothing is changed.
- To switch styles or upgrade from v1, just run the patcher again with the option you want.
- Game updates may overwrite the file; just run the patcher again.
- Icons keep the original 32x32 size, so no configuration needs to change.

## Licença / License
MIT. Ícones, scripts e documentação: © 2026 Alef Cauan Sousa Rodrigues. Fear & Hunger é propriedade de seu desenvolvedor; este projeto não é afiliado a ele. / Fear & Hunger belongs to its developer; this project is not affiliated with them.
