# Organizador de Arquivos Automático em Python

## Sobre o Projeto
Um script em Python desenvolvido para automatizar a organização de arquivos em diretórios bagunçados. O programa lê a extensão de cada arquivo e o move automaticamente para a pasta correspondente (Documentos, Imagens, Músicas ou Vídeos) no diretório principal do usuário.

## Funcionalidades
* **Mapeamento Inteligente:** Utiliza Dicionários (`dict`) para relacionar categorias de pastas a múltiplas extensões.

* **Multiplataforma:** Devido o uso da biblioteca `pathlib`, o script identifica automaticamente o sistema operacional e a pasta "Home" do usuário (funciona perfeitamente em Windows, Linux e macOS).

* **Criação Dinâmica:** Caso a pasta de destino (ex: "Imagens") não existir no computador, o script a cria automaticamente antes de mover o arquivo.

## Tecnologias e Bibliotecas
* **Python 3.13.13**
* `pathlib` (Manipulação moderna de caminhos de sistema)
* `shutil` (Movimentação de arquivos)

## Como Executar

1. Clone este repositório para a sua máquina:
```bash
git clone [https://github.com/Juan80758/Organiza-Arquivos.git]
```

2. Execute na pasta do projeto e execute o script no terminal
```bash
 cd Organiza-Arquivos

 #Execute o programa
 python main.py
 ```
3. Quando o terminal pedir, digite o caminho completo da pasta que deseja organizar. Exemplo:
```
C:\Users\Usuario\Downloads
```
Desenvolvido por Juan Victor Santana dos Santos