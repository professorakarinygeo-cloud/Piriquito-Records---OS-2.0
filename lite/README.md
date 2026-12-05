# Piriquito OS Lite 🐦

Versão leve e **independente** do Piriquito OS 2.0, baseada em Debian 12 e XFCE, para PC x86_64.

## Incluído
- Desktop XFCE, gerenciador de arquivos Thunar, Mousepad, Firefox ESR e terminal;
- Piriquito Paint: desenho com mouse e salvamento PNG;
- Piriquito Records: aplicativo **local de verdade**, com catálogo de lançamentos salvo em JSON; não é um simples link ao site nem distribui músicas;
- Personalização de wallpaper pelo XFCE e fundo Piriquito Lite em SVG;
- Atalhos com comandos para aplicativos realmente instalados.

## Gerar ISO
Em ambiente Debian/Ubuntu Linux com sudo:
```bash
sudo apt-get update
sudo apt-get install -y live-build
bash lite/build-lite.sh
```
A ISO final sai em `lite/Piriquito-OS-Lite.iso` quando a compilação termina. Pode demorar e depende da rede e espaço. **Não foi compilada nem testada aqui**.

## GitHub Actions
O workflow Lite compila manualmente ou com push na pasta `lite/`. Baixe o artefato de uma execução concluída; não confunda arquivos do código com a ISO.

## Observações
Esta é uma distribuição live inicial. Faça testes em máquina virtual antes de instalar ou gravar em pendrive. O wallpaper é uma ilustração SVG original alusiva à Catedral de São Basílio, não uma fotografia.
