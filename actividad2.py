import flet as ft

def main(page: ft.Page):
    page.title = "Grupo 4"
    page.window_width = 600
    page.window_height = 500
    page.padding = 20
    page.bgcolor = "#1a1b26"

    nombre_field = ft.TextField(
        label="Nombre",
        border_color="#7aa2f7",
        focused_border_color="#bb9af7",
        label_style=ft.TextStyle(color="#a9b1d6"),
        text_style=ft.TextStyle(color="#c0caf5"),
        bgcolor="#24283b",
        width=550
    )
    apellidos_field = ft.TextField(
        label="Apellidos",
        border_color="#7aa2f7",
        focused_border_color="#bb9af7",
        label_style=ft.TextStyle(color="#a9b1d6"),
        text_style=ft.TextStyle(color="#c0caf5"),
        bgcolor="#24283b",
        width=550
    )

    archivos_finales = ft.Column(spacing=5)

    def guardar_click(e):
        nombre = nombre_field.value.strip()
        apellidos = apellidos_field.value.strip()
        if not nombre:
            page.snack_bar = ft.SnackBar(
                content=ft.Text("⚠️ Por favor, ingresa al menos un nombre."),
                bgcolor="#f7768e"
            )
            page.snack_bar.open = True
            page.update()
            return
        
        fichero = f"📄 {nombre} {apellidos}".strip()

        nuevo_archivo = ft.Container(
            padding=ft.padding.only(left=20),
            content=ft.ListTile(
                title=ft.Text(fichero, color="#c0caf5"),
                bgcolor="#343a5d"
            )
        )
        archivos_finales.controls.append(nuevo_archivo)
        archivos_finales.update()

        page.snack_bar = ft.SnackBar(
            content=ft.Text(f"✅ Guardado: {fichero}"),
            bgcolor="#7aa2f7"
        )
        page.snack_bar.open = True
        page.update()

        nombre_field.value = ""
        apellidos_field.value = ""
        page.update()

    guardar_btn = ft.ElevatedButton(
        text="Guardar",
        bgcolor="#7aa2f7",
        color="#1a1b26",
        on_click=guardar_click,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10)
        )
    )

    tree = ft.Column(
        controls=[
            ft.Container(
                padding=ft.padding.only(left=0),
                content=ft.ExpansionTile(
                    title=ft.Text("📁 Exámenes finales", color="#c0caf5"),
                    bgcolor="#24283b",
                    collapsed_bgcolor="#24283b",
                    text_color="#c0caf5",
                    controls=[
                        ft.Container(
                            padding=ft.padding.only(left=20),
                            content=ft.ExpansionTile(
                                title=ft.Text("📁 Windows", color="#c0caf5"),
                                bgcolor="#2a2e45",
                                collapsed_bgcolor="#2a2e45",
                                controls=[
                                    ft.Container(
                                        padding=ft.padding.only(left=40),
                                        content=ft.ExpansionTile(
                                            title=ft.Text("📁 Prácticos", color="#c0caf5"),
                                            bgcolor="#2f3451",
                                            collapsed_bgcolor="#2f3451",
                                            controls=[
                                                ft.Container(
                                                    padding=ft.padding.only(left=60),
                                                    content=ft.ListTile(
                                                        title=ft.Text("📁 Comprimidos", color="#c0caf5"),
                                                        bgcolor="#343a5d"
                                                    ),
                                                ),
                                                ft.Container(
                                                    padding=ft.padding.only(left=60),
                                                    content=ft.ListTile(
                                                        title=ft.Text("📁 Sistemas", color="#c0caf5"),
                                                        bgcolor="#343a5d"
                                                    ),
                                                ),
                                            ]
                                        ),
                                    ),
                                    ft.Container(
                                        padding=ft.padding.only(left=40),
                                        content=ft.ExpansionTile(
                                            title=ft.Text("📁 Teóricos", color="#c0caf5"),
                                            bgcolor="#2f3451",
                                            collapsed_bgcolor="#2f3451",
                                            controls=[
                                                ft.Container(
                                                    padding=ft.padding.only(left=60),
                                                    content=ft.ListTile(
                                                        title=ft.Text("📁 BackUp", color="#c0caf5"),
                                                        bgcolor="#343a5d"
                                                    ),
                                                ),
                                                ft.Container(
                                                    padding=ft.padding.only(left=60),
                                                    content=ft.ListTile(
                                                        title=ft.Text("📁 Comprimir", color="#c0caf5"),
                                                        bgcolor="#343a5d"
                                                    ),
                                                ),
                                                ft.Container(
                                                    padding=ft.padding.only(left=60),
                                                    content=ft.ListTile(
                                                        title=ft.Text("📁 Hardware", color="#c0caf5"),
                                                        bgcolor="#343a5d"
                                                    ),
                                                ),
                                            ]
                                        ),
                                    ),
                                ]
                            ),
                        ),
                        ft.Container(
                            padding=ft.padding.only(left=20),
                            content=ft.ExpansionTile(
                                title=ft.Text("📁 Word", color="#c0caf5"),
                                bgcolor="#2a2e45",
                                collapsed_bgcolor="#2a2e45",
                                controls=[
                                    ft.Container(
                                        padding=ft.padding.only(left=40),
                                        content=ft.ListTile(
                                            title=ft.Text("📁 Pantallazos", color="#c0caf5"),
                                            bgcolor="#2f3451"
                                        ),
                                    ),
                                ]
                            ),
                        ),
                        archivos_finales
                    ]
                ),
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
    )

    tree_container = ft.Container(
        content=tree,
        border=ft.border.all(2, "#7aa2f7"),
        border_radius=8,
        padding=10,
        bgcolor="#1f2335",
        width=550,
        height=250,
    )

    page.add(
        ft.Column(
            controls=[
                nombre_field,
                apellidos_field,
                ft.Row([guardar_btn], alignment=ft.MainAxisAlignment.START),
                ft.Container(height=10),
                tree_container,
            ],
            spacing=15,
        )
    )

ft.app(target=main, view=ft.WEB_BROWSER)
