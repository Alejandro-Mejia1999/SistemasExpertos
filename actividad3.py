import flet as ft

def main(page: ft.Page):
    page.title = "Smart Home Control"
    page.padding = 0
    page.bgcolor = "#1a1a1a"
    page.window_width = 1200
    page.window_height = 800
    
    MIN_WIDTH = 80
    MAX_WIDTH = 200
    siderbar_extendido = False
  
    expanded_items = {"home": False, "active_submenu": "Dashboard"} 
    
    def toggle_sidebar(e):
        nonlocal siderbar_extendido
        siderbar_extendido = not siderbar_extendido
        
        sidebar_container.width = MAX_WIDTH if siderbar_extendido else MIN_WIDTH
        
       
        for control in sidebar_content.controls[3:]:
            if isinstance(control, ft.Column):
                if len(control.controls) > 0 and isinstance(control.controls[0].content, ft.Row):
                    text_control = control.controls[0].content.controls[1]
                    text_control.visible = siderbar_extendido
            elif isinstance(control, ft.Container):
                if isinstance(control.content, ft.Row):
                    text_control = control.content.controls[1]
                    text_control.visible = siderbar_extendido
        
        page.update()


    
    def create_sidebar():
        
        
        def on_hover_item(e):
           
            e.control.bgcolor = "#ffffff1a" if e.data == "true" else None
           
            if isinstance(e.control.content, ft.Row) and len(e.control.content.controls) > 0:
                 e.control.content.controls[0].color = "#f2a032" if e.data == "true" else "#9e9e9e"
            page.update()

        def on_hover_submenu(e):
           
            is_active = expanded_items.get("active_submenu") == e.control.content.value
            e.control.bgcolor = "#ffffff1a" if e.data == "true" and not is_active else ("#f2a03233" if is_active else None)
            page.update()

        
        
        def toggle_menu_item(menu_name):
            def handler(e):
                if menu_name == "home":
                    current_state = expanded_items.get(menu_name, False)
                    expanded_items[menu_name] = not current_state
                    page.update() 
            return handler
        
       
        def select_submenu_item(text):
            def handler(e):
                expanded_items["active_submenu"] = text
               # print(f"Clicked: {text}")
                page.update()
            return handler
        
       
        def create_submenu_item(text):
            is_active = expanded_items.get("active_submenu") == text
            
            return ft.Container(
                content=ft.Text(
                    text,
                    size=13,
                 
                    color="white" if is_active else "#ffffffb3", 
                ),
                padding=ft.padding.symmetric(vertical=8, horizontal=15),
                margin=ft.margin.only(left=20, right=8, bottom=4),
                border_radius=8,
           
                bgcolor="#f2a03233" if is_active else None, 
                on_click=select_submenu_item(text),
                on_hover=on_hover_submenu
            )
        
        nav_controls = []
        
      
        nav_controls.append(
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Icon("menu_open_rounded", color="white", size=24),
                        ft.Text("Menu", color="white", size=16, visible=siderbar_extendido)
                    ],
                    spacing=10,
                    alignment=ft.MainAxisAlignment.START 
                ),
                padding=12,
                on_click=toggle_sidebar,
                margin=ft.margin.only(bottom=20)
            )
        )
        
     
        nav_controls.append(
            ft.Container(
                content=ft.Icon("apps_rounded", color="white", size=28),
                padding=12,
                margin=ft.margin.only(bottom=20)
            )
        )
        
        menu_structure = [
            {"name": "home", "icon": "home_rounded", "text": "Home", "submenus": ["Dashboard", "Overview", "Summary"]},
            {"name": "grid", "icon": "grid_view_rounded", "text": "Rooms", "submenus": []},
            {"name": "devices", "icon": "devices_rounded", "text": "Devices", "submenus": []},
            {"name": "chart", "icon": "bar_chart_rounded", "text": "Charts", "submenus": []},
            {"name": "settings", "icon": "settings_rounded", "text": "Settings", "submenus": []},
        ]
       
        for i, item in enumerate(menu_structure):
            menu_name = item["name"]
            is_expanded = expanded_items.get(menu_name, False)
            is_expandable = menu_name == "home" and item["submenus"]
            
           
            icon_color = "#9e9e9e" 
            
           
            main_button_content = ft.Container(
                content=ft.Row(
                    controls=[
                        
                        ft.Icon(item["icon"], color=icon_color, size=24), 
                       
                        ft.Text(item["text"], color="white", size=14, visible=siderbar_extendido, expand=True),
                       
                        ft.Icon(
                            "keyboard_arrow_up_rounded" if is_expanded else "keyboard_arrow_down_rounded",
                            color="#ffffff80",
                            size=20,
                            visible=is_expandable and siderbar_extendido
                        )
                    ],
                    spacing=15,
                    alignment=ft.MainAxisAlignment.START 
                ),
                padding=12,
                border_radius=12,
              
                bgcolor=None, 
                on_click=toggle_menu_item(menu_name) if is_expandable else (lambda e, name=menu_name: print(f"Clicked static: {name}")),
                on_hover=on_hover_item 
            )
            
            if is_expandable:
              
                submenus_controls = [create_submenu_item(sub) for sub in item["submenus"]]
                
                nav_controls.append(
                    ft.Column(
                        controls=[
                            main_button_content,
                            ft.Column(
                                controls=submenus_controls,
                                spacing=0,
                                visible=is_expanded, 
                                animate_size=200 
                            )
                        ],
                        spacing=4 
                    )
                )
            else:
              
                nav_controls.append(main_button_content)
     
        nav_controls.append(
            ft.Container(
                content=ft.CircleAvatar(
                    foreground_image_src="capi.jpg",
                    radius=20
                ),
                margin=ft.margin.only(top=20)
            )
        )
        
        sidebar_content = ft.Column(
            controls=nav_controls,
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            spacing=4,
            scroll=ft.ScrollMode.AUTO
        )
        
        return sidebar_content
    
    
    
    sidebar_content = create_sidebar()
    
    sidebar_container = ft.Container(
        content=sidebar_content,
        width=MAX_WIDTH,
        height=page.height,
        bgcolor="#0000004d",
        border_radius=ft.border_radius.only(top_right=20, bottom_right=20),
        padding=20,
        blur=ft.Blur(10, 10, ft.BlurTileMode.MIRROR),
        animate_size=300
    )
    
    def create_room_card(title, subtitle, image_url, value, unit, icon):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(title, size=14, weight=ft.FontWeight.W_600, color="#000000dd"),
                            ft.Icon("more_horiz", size=20, color="#00000089")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Text(subtitle, size=11, color="#00000089"),
                    ft.Container(height=10),
                    ft.Container(
                        content=ft.Image(
                            src=image_url,
                            width=120,
                            height=120,
                            fit=ft.ImageFit.CONTAIN
                        ),
                        alignment=ft.alignment.center
                    ),
                    ft.Container(height=5),
                    ft.Row(
                        controls=[
                            ft.Text(f"{value}{unit}", size=13, weight=ft.FontWeight.W_500, color="#000000dd"),
                            ft.Container(
                                content=ft.Icon(icon, size=16, color="white"),
                                bgcolor="#000000dd",
                                border_radius=20,
                                padding=6
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ],
                spacing=5
            ),
            width=180,
            padding=20,
            bgcolor="white",
            border_radius=20,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color="#0000001a",
                offset=ft.Offset(0, 5)
            )
        )
  
    def create_light_card():
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text("Living room", size=14, weight=ft.FontWeight.W_600, color="white"),
                            ft.Icon("more_horiz", size=20, color="#ffffffb3")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Text("Smart Lamp", size=11, color="#ffffffb3"),
                    ft.Container(height=10),
                    ft.Container(
                        content=ft.Icon("lightbulb_rounded", size=80, color="#ffd54f"),
                        alignment=ft.alignment.center,
                        height=120
                    ),
                    ft.Container(height=5),
                    ft.Row(
                        controls=[
                            ft.Text("70%", size=13, weight=ft.FontWeight.W_500, color="white"),
                            ft.Container(
                                content=ft.Icon("power_settings_new_rounded", size=16, color="white"),
                                bgcolor="#ffffff4d",
                                border_radius=20,
                                padding=6
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ],
                spacing=5
            ),
            width=180,
            padding=20,
            bgcolor="#5a7a9ae6",
            border_radius=20,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color="#00000033",
                offset=ft.Offset(0, 5)
            )
        )
    
  
    def create_speaker_card():
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text("Speakers", size=14, weight=ft.FontWeight.W_600, color="#000000dd"),
                            ft.Icon("more_horiz", size=20, color="#00000089")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Text("Sonos", size=11, color="#00000089"),
                    ft.Container(height=10),
                    ft.Container(
                        content=ft.CircleAvatar(
                            foreground_image_src="https://i.pravatar.cc/150?img=45",
                            radius=50
                        ),
                        alignment=ft.alignment.center,
                        height=120
                    ),
                    ft.Container(height=5),
                    ft.Row(
                        controls=[
                            ft.IconButton("shuffle_rounded", icon_size=18, icon_color="#00000089"),
                            ft.IconButton("skip_previous_rounded", icon_size=20, icon_color="#000000dd"),
                            ft.Container(
                                content=ft.Icon("pause_rounded", size=20, color="white"),
                                bgcolor="#000000dd",
                                border_radius=20,
                                padding=8
                            ),
                            ft.IconButton("skip_next_rounded", icon_size=20, icon_color="#000000dd"),
                            ft.IconButton("repeat_rounded", icon_size=18, icon_color="#00000089"),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ],
                spacing=5
            ),
            width=180,
            padding=20,
            bgcolor="white",
            border_radius=20,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color="#0000001a",
                offset=ft.Offset(0, 5)
            )
        )
 
    def create_rooms_panel():
        rooms = [
            ("Bedroom", "2 devices", "bed_rounded"),
            ("Kitchen", "4 devices", "kitchen_rounded"),
            ("Living room", "3 devices", "weekend_rounded"),
            ("Bathroom", "2 devices", "bathroom_rounded"),
            ("Laundry", "1 device", "local_laundry_service_rounded"),
        ]
        
        room_items = []
        for i, (name, devices, icon) in enumerate(rooms):
            room_items.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(icon, size=20, color="#000000dd"),
                            ft.Column(
                                controls=[
                                    ft.Text(name, size=13, weight=ft.FontWeight.W_500, color="#000000dd"),
                                    ft.Text(devices, size=11, color="#00000089")
                                ],
                                spacing=2,
                                expand=True
                            ),
                            ft.Icon("chevron_right_rounded", size=20, color="#00000089")
                        ],
                        spacing=15
                    ),
                    padding=15,
                    bgcolor="#ffffff80" if i == 0 else None,
                    border_radius=12,
                    on_click=lambda e: None
                )
            )
        
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text("Rooms", size=18, weight=ft.FontWeight.W_600, color="#000000dd"),
                            ft.Icon("search_rounded", size=22, color="#00000089")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Container(height=10),
                    *room_items
                ],
                spacing=8
            ),
            width=280,
            padding=25,
            bgcolor="#ffffffb3",
            border_radius=20,
            blur=ft.Blur(10, 10, ft.BlurTileMode.MIRROR)
        )
    
    # Main content area
    def create_main_content():
        # Header with time chips
        header = ft.Row(
            controls=[
                ft.Container(
                    content=ft.Text("9 AM", size=12, color="#000000dd"),
                    padding=ft.padding.symmetric(horizontal=15, vertical=8),
                    bgcolor="white",
                    border_radius=20
                ),
                ft.Container(
                    content=ft.Text("12 PM", size=12, color="#000000dd"),
                    padding=ft.padding.symmetric(horizontal=15, vertical=8),
                    bgcolor="white",
                    border_radius=20
                ),
                ft.Container(
                    content=ft.Text("3 PM", size=12, color="#000000dd"),
                    padding=ft.padding.symmetric(horizontal=15, vertical=8),
                    bgcolor="white",
                    border_radius=20
                ),
                ft.Container(
                    content=ft.Text("6 PM", size=12, color="#000000dd"),
                    padding=ft.padding.symmetric(horizontal=15, vertical=8),
                    bgcolor="white",
                    border_radius=20
                ),
                ft.Container(
                    content=ft.Icon("notifications_rounded", size=18, color="#000000dd"),
                    padding=8,
                    bgcolor="white",
                    border_radius=20
                )
            ],
            spacing=10,
            alignment=ft.MainAxisAlignment.END
        )
        
        # Main room image
        main_image = ft.Container(
            content=ft.Image(
                src="https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=80",
                fit=ft.ImageFit.COVER,
                border_radius=20
            ),
            width=600,
            height=350,
            border_radius=20,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=20,
                color="#00000033",
                offset=ft.Offset(0, 10)
            )
        )
        
        # Control cards row
        cards_row = ft.Row(
            controls=[
                create_room_card(
                    "Bedroom",
                    "Robot Vacuum Cleaner",
                    "https://cdn-icons-png.flaticon.com/512/2917/2917995.png",
                    "82",
                    "%",
                    "power_settings_new_rounded"
                ),
                create_light_card(),
                create_speaker_card()
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO
        )
        
        return ft.Column(
            controls=[
                header,
                ft.Container(height=20),
                main_image,
                ft.Container(height=25),
                cards_row
            ],
            expand=True
        )
    
    # 3. Main layout (usa el nuevo sidebar_container)
    main_layout = ft.Row(
        controls=[
            sidebar_container,
            ft.Container(
                content=create_main_content(),
                expand=True,
                padding=30
            ),
            create_rooms_panel()
        ],
        spacing=0,
        expand=True
    )
    
    # Add background image
    page.add(
        ft.Stack(
            controls=[
                ft.Container(
                    content=ft.Image(
                        src="https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1200&q=80",
                        fit=ft.ImageFit.COVER,
                        opacity=0.3
                    ),
                    expand=True
                ),
                main_layout
            ],
            expand=True
        )
    )

ft.app(target=main)