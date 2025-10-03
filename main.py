import flet as ft

def main(page: ft.Page):
    page.title = "Meu App Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    nome = ft.TextField(label="Digite o seu nome")
    saudacao = ft.Text()

    def clicar_botao(e):
        saudacao.value = f"Olá, {nome.value}!"
        page.update()

    botao = ft.ElevatedButton("Dizer Olá", on_click=clicar_botao)
    page.add(nome, botao, saudacao)

ft.app(target=main)