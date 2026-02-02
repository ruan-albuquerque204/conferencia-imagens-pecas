# Conferência Imagens Peças - PCícero

## Descrição

A aplicação realiza uma verificação em umas pasta destinada ao armazenamento de imagens de peça e gera um relatório 
para que equipe responsável possa realizar uma vistoria de tudo cadastrado.

A linguagem de programação utilizada foi **Python** juntamente com a biblioteca **openpyxl**.

Esse projeto foi desenvolvido com o intuito de auxiliar a equipe de Cadastro de Peças, possibilitando uma vistoria 
mais prática e assim regularizar as imagens utilizadas das peças pela equipe de vendas.

## Pre requisitos

Itens necessários para a execução do projeto:

- [Python](https://www.python.org/downloads/)

## Configurando Variáveis .env

Utilize o seguinte exemplo de .env para configurar seu projeto na fase de teste, caso não seja configurado, o programa 
utilizará os caminhos oficiais

```yaml
${REPORTS_DIR}: diretório onde serão salvos os relatórios
${PRODUCTS_DIR}: diretório das peças que serão analisadas
```

## Inicialização

Com o python já instalado, execute o seguinte comando:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Como Usar

Insira dentro das variáveis de ambiente ou modifique o diretório padrão para o local das peças que serão verificados.
Para que funcione da forma correta, assegure que as pastas das peças sigam o seguinte formato: `${PRODUCTS_DIR}\{primeiros_digitos_codigo}\{codigo_peca}`.

## Owner

<table>
  <tr>
    <td align="center">
      <a href="#">
        <img src="https://avatars.githubusercontent.com/u/119131595?v=4" width="100px;" alt="Ruan Albuquerque Profile Picture"/><br>
        <sub>
          <b>Ruan Albuquerque</b>
        </sub>
      </a>
    </td>
  </tr>
</table>
