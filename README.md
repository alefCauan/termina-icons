# Termina Menu Icons

![preview](preview.png)

**PT-BR** | [English](#english)

Mod não oficial para **Fear & Hunger 2: Termina** que troca as letras góticas da coluna lateral do menu de party por ícones fáceis de reconhecer (Item, Equip, Synthesis, Skill, Quit, Options).

O pacote **não contém nenhum arquivo do jogo**. O instalador altera a *sua* cópia, depois de conferir que ela é a esperada, e guarda um backup. É necessário ter o jogo.

## Instalar
1. Instale o [Python 3](https://www.python.org/downloads/) e o Pillow: `pip install pillow`
2. Feche o jogo e baixe esta pasta.
3. Rode: `python3 patcher.py`
   (ele procura o jogo na pasta padrão da Steam; se não achar: `python3 patcher.py "<pasta www do jogo>"`)

## Desinstalar
`python3 patcher.py --restore`
(usa o backup `IconSet.rpgmvp.bak`, criado em `www/img/system/`). Verificar a integridade dos arquivos na Steam também restaura o original.

## Observações
- Só mexe nos tiles 1, 2, 3, 4, 6 e 7 do `IconSet`. Se o seu `IconSet` for diferente (outra versão do jogo), nada é alterado.
- Atualizações do jogo podem sobrescrever o arquivo; basta rodar o instalador de novo.
- Os ícones são do mesmo tamanho que os originais (32x32), então nenhuma configuração precisa mudar.

---

## English

Unofficial mod for **Fear & Hunger 2: Termina** that replaces the gothic letters in the party menu's side column with icons that are easier to recognise (Item, Equip, Synthesis, Skill, Quit, Options).

This package **ships no game files**. The patcher modifies *your own* copy, after checking it is the expected one, and keeps a backup. You need to own the game.

### Install
1. Install [Python 3](https://www.python.org/downloads/) and Pillow: `pip install pillow`
2. Close the game and download this folder.
3. Run: `python3 patcher.py`
   (it looks in the default Steam location; otherwise: `python3 patcher.py "<game www folder>"`)

### Uninstall
`python3 patcher.py --restore`
(uses the backup `IconSet.rpgmvp.bak` created in `www/img/system/`). Verifying game files on Steam also restores the original.

### Notes
- Only tiles 1, 2, 3, 4, 6 and 7 of `IconSet` are touched. If your `IconSet` differs (another game version), nothing is changed.
- Game updates may overwrite the file; just run the patcher again.
- Icons keep the original 32x32 size, so no configuration needs to change.

## Ingame Result

![Resultado ingame](game-preview.png)

## Licença / License
MIT. Ícones, scripts e documentação: © 2026 Alef Cauan Sousa Rodrigues. Fear & Hunger é propriedade de seu desenvolvedor; este projeto não é afiliado a ele. / Fear & Hunger belongs to its developer; this project is not affiliated with them.
