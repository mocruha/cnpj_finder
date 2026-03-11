import flet as ft
import requests


def clean_cnpj(raw_cnpj: str) -> str :
    cnpj = "".join(c for c in raw_cnpj if c.isdigit())
    return cnpj



def get_cnpj_active(cnpj: str) -> dict:
    r = requests.get(f'https://receitaws.com.br/v1/cnpj/{cnpj}')

    wanted_fields = ['situacao', 'nome', 'logradouro',
                     'numero', 'complemento', 'municipio',
                     'bairro', 'uf', 'cep', 'email', 'telefone']

    if r.json()['situacao'] == 'ATIVA':
        data = r.json()
        final = {field: data[field] for field in wanted_fields if field in data}

        return final
    



CNPJ = '37.202.552/0001-92'


def main():
    print("Hello from cnpj-finder!")
    print(get_cnpj_active(clean_cnpj(CNPJ)))


if __name__ == "__main__":
    main()
