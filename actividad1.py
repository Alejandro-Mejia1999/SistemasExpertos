import flet as ft


def main(page: ft.Page):
    page.title = "Trolli"
    page.padding = 0
    page.bgcolor = "#7FA5B8"

    doing_cards = ["Testing new Flet"]
    done_cards = ["Released Flet"]
    
    def create_card(text, column_name):
        """Create a draggable card with checkbox"""
        checkbox = ft.Checkbox(label=text, value=False)
        
        card = ft.Container(
            content=checkbox,
            bgcolor="white",
            border_radius=8,
            padding=12,
            margin=ft.margin.only(bottom=8),
        )
        return card
    
    def add_card_to_column(e, column_name, text_field, cards_container, cards_list):
        """Add a new card to the specified column"""
        if text_field.value and text_field.value.strip():
            cards_list.append(text_field.value)
            new_card = create_card(text_field.value, column_name)
            cards_container.controls.append(new_card)
            text_field.value = ""
            page.update()
    
    def create_column(title, bg_color, cards_list, column_name):
        """Create a kanban column"""
    
        new_card_field = ft.TextField(
            hint_text="new card name",
            border_color="transparent",
            bgcolor="white",
            filled=True,
            border_radius=8,
            content_padding=12,
            text_size=14,
        )
        
        cards_container = ft.Column(
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
        )
        
        for card_text in cards_list:
            cards_container.controls.append(create_card(card_text, column_name))
        
        add_button = ft.TextButton(
            text="add card",
            icon="add",
            style=ft.ButtonStyle(
                color={"": "#101113"},
            ),
            on_click=lambda e: add_card_to_column(
                e, column_name, new_card_field, cards_container, cards_list
            ),
        )
        

        header = ft.Row(
            controls=[
                ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color="#172B4D"),
                ft.IconButton(
                    icon="more_horiz",
                    icon_size=20,
                    icon_color="#172B4D",
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )
        
        column = ft.Container(
            content=ft.Column(
                controls=[
                    header,
                    new_card_field,
                    add_button,
                    cards_container,
                ],
                spacing=12,
            ),
            bgcolor=bg_color,
            border_radius=12,
            padding=16,
            width=280,
            height=500,
        )
        
        return column
    
    sidebar = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Workspace", size=14, color="#5E6C84", weight=ft.FontWeight.W_500),
                ft.Divider(height=1, color="#DFE1E6"),
                ft.ListTile(
                    leading=ft.Icon("dashboard", color="#5E6C84", size=20),
                    title=ft.Text("Boards", size=14, color="#172B4D"),
                    dense=True,
                ),
                ft.ListTile(
                    leading=ft.Icon("person", color="#5E6C84", size=20),
                    title=ft.Text("Members", size=14, color="#172B4D"),
                    dense=True,
                ),
                ft.Container(height=20),
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon("chevron_right", color="#172B4D", size=20),
                            ft.Text("My First Board", size=14, color="#172B4D"),
                        ],
                        spacing=8,
                    ),
                    bgcolor="white",
                    border_radius=8,
                    padding=12,
                ),
            ],
            spacing=8,
        ),
        bgcolor="#EDEFF2",
        padding=20,
        width=230,
        height=page.height,
    )
    
    
    header = ft.Container(
        content=ft.Row(
            controls=[
                ft.IconButton(
                    icon="grid_3x3",
                    icon_color="black",
                    icon_size=24,
                ),
                ft.Text(
                    "Trolli",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color="black",
                    font_family="Brush Script MT",
                ),
                ft.Container(expand=True),
                ft.IconButton(
                    icon="more_horiz",
                    icon_color="white",
                    icon_size=24,
                ),
            ],
            alignment=ft.MainAxisAlignment.START,
        ),
        bgcolor="#0079BF",
        padding=ft.padding.symmetric(horizontal=16, vertical=8),
        height=60,
    )
    
    doing_column = create_column("Doing", "#F5DD29", doing_cards, "doing")
    done_column = create_column("Done", "#B3D94C", done_cards, "done")
    
    add_column_button = ft.Container(
        content=ft.Row(
            controls=[
                ft.Icon("add", color="black", size=20),
                ft.Text("Add another list", size=14, color="black"),
            ],
            spacing=8,
        ),
        bgcolor="#FFFFFF3D",
        border_radius=12,
        padding=16,
        width=280,
    )
    
    board = ft.Container(
        content=ft.Row(
            controls=[
                doing_column,
                done_column,
                add_column_button,
            ],
            spacing=16,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=20,
        expand=True,
    )
    
    main_content = ft.Column(
        controls=[
            header,
            ft.Row(
                controls=[
                    sidebar,
                    board,
                ],
                spacing=0,
                expand=True,
            ),
        ],
        spacing=0,
        expand=True,
    )
    
    page.add(main_content)


ft.app(target=main)
