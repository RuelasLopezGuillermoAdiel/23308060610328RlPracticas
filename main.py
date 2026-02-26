import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de propinas"
    
    #Texto simple
    page.add(ft.Text(value="Hello, word!"))
    
    #Texto con estilo
    page.add(ft.Text(
        value="Hola Mundo",
        size=24,
        color=ft.Colors.BLUE,
        weight=ft.FontWeight.BOLD,
        italic=False,
        text_align=ft.TextAlign.CENTER,
        max_lines=2,
        overflow=ft.TextOverflow.ELLIPSIS
    ))

#imagen
    page.add(ft.Image(
        src="https://picsum.photos/200/200",
        width=200,
        height=200,
        fit="cover",
        border_radius=ft.BorderRadius.all(10),
        repeat=ft.ImageRepeat.NO_REPEAT
    ))
    
    #divisores
    page.add(ft.Divider(height=10, thickness=2, color=ft.Colors.GREY_400))
    page.add(ft.Row([
        ft.VerticalDivider(width=10, thickness=2, color=ft.Colors.GREY_400)
    ]))
ft.run(main)
        
