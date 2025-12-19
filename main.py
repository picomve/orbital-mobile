import flet as ft

def main(page: ft.Page):
    # Setup the page (screen)
    page.title = "Orbital Mobile"
    page.theme_mode = ft.ThemeMode.LIGHT
    
    # Store current view index
    current_view = {"index": 0}
    
    # Main Page View
    def show_main_page():
        return ft.View(
            "/",
            [
                ft.AppBar(title=ft.Text("Orbital Mobile"), bgcolor="#E0E0E0"),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Main Menu",
                                size=32,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER
                            ),
                            ft.Divider(height=20, color="transparent"),
                            ft.ElevatedButton(
                                "Connect",
                                icon=ft.Icons.WIFI,
                                on_click=lambda _: navigate_to("/connect"),
                                style=ft.ButtonStyle(
                                    color="white",
                                    bgcolor="#1976D2",
                                    padding=20,
                                ),
                                width=300,
                                height=60,
                            ),
                            ft.Divider(height=10, color="transparent"),
                            ft.ElevatedButton(
                                "Sound Control",
                                icon=ft.Icons.VOLUME_UP,
                                on_click=lambda _: navigate_to("/sound"),
                                style=ft.ButtonStyle(
                                    color="white",
                                    bgcolor="#388E3C",
                                    padding=20,
                                ),
                                width=300,
                                height=60,
                            ),
                            ft.Divider(height=10, color="transparent"),
                            ft.ElevatedButton(
                                "Presentation Control",
                                icon=ft.Icons.SLIDESHOW,
                                on_click=lambda _: navigate_to("/presentation"),
                                style=ft.ButtonStyle(
                                    color="white",
                                    bgcolor="#7B1FA2",
                                    padding=20,
                                ),
                                width=300,
                                height=60,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                    ),
                    padding=20,
                    expand=True,
                ),
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
        )
    
    # Connect Page View
    def show_connect_page():
        return ft.View(
            "/connect",
            [
                ft.AppBar(
                    title=ft.Text("Connect"),
                    bgcolor="#E0E0E0",
                    leading=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        on_click=lambda _: navigate_to("/"),
                    ),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Connection Settings",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER
                            ),
                            ft.Divider(height=30, color="transparent"),
                            ft.TextField(
                                label="Server IP Address",
                                hint_text="192.168.1.100",
                                width=300,
                            ),
                            ft.Divider(height=10, color="transparent"),
                            ft.TextField(
                                label="Port",
                                hint_text="8080",
                                width=300,
                            ),
                            ft.Divider(height=20, color="transparent"),
                            ft.ElevatedButton(
                                "Connect",
                                icon=ft.Icons.CHECK_CIRCLE,
                                on_click=lambda _: None,  # TODO: Add connection logic
                                width=200,
                                height=50,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                    ),
                    padding=20,
                    expand=True,
                ),
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
        )
    
    # Sound Control Page View
    def show_sound_page():
        volume_level = ft.Text("50", size=32, weight=ft.FontWeight.BOLD)
        
        def volume_up(e):
            current = int(volume_level.value)
            if current < 100:
                volume_level.value = str(current + 10)
                page.update()
        
        def volume_down(e):
            current = int(volume_level.value)
            if current > 0:
                volume_level.value = str(current - 10)
                page.update()
        
        return ft.View(
            "/sound",
            [
                ft.AppBar(
                    title=ft.Text("Sound Control"),
                    bgcolor="#E0E0E0",
                    leading=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        on_click=lambda _: navigate_to("/"),
                    ),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Sound Control",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER
                            ),
                            ft.Divider(height=40, color="transparent"),
                            volume_level,
                            ft.Text("Volume Level", size=16),
                            ft.Divider(height=30, color="transparent"),
                            ft.Row(
                                [
                                    ft.IconButton(
                                        ft.Icons.VOLUME_DOWN,
                                        on_click=volume_down,
                                        icon_size=40,
                                        tooltip="Decrease Volume",
                                    ),
                                    ft.IconButton(
                                        ft.Icons.VOLUME_MUTE,
                                        on_click=lambda _: None,  # TODO: Add mute logic
                                        icon_size=40,
                                        tooltip="Mute",
                                    ),
                                    ft.IconButton(
                                        ft.Icons.VOLUME_UP,
                                        on_click=volume_up,
                                        icon_size=40,
                                        tooltip="Increase Volume",
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                    ),
                    padding=20,
                    expand=True,
                ),
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
        )
    
    # Presentation Control Page View
    def show_presentation_page():
        return ft.View(
            "/presentation",
            [
                ft.AppBar(
                    title=ft.Text("Presentation Control"),
                    bgcolor="#E0E0E0",
                    leading=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        on_click=lambda _: navigate_to("/"),
                    ),
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Presentation Control",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER
                            ),
                            ft.Divider(height=50, color="transparent"),
                            ft.Row(
                                [
                                    ft.ElevatedButton(
                                        "Previous Slide",
                                        icon=ft.Icons.ARROW_BACK,
                                        on_click=lambda _: None,  # TODO: Add previous slide logic
                                        style=ft.ButtonStyle(
                                            padding=20,
                                        ),
                                        width=200,
                                        height=60,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            ft.Divider(height=20, color="transparent"),
                            ft.Row(
                                [
                                    ft.ElevatedButton(
                                        "Next Slide",
                                        icon=ft.Icons.ARROW_FORWARD,
                                        on_click=lambda _: None,  # TODO: Add next slide logic
                                        style=ft.ButtonStyle(
                                            padding=20,
                                        ),
                                        width=200,
                                        height=60,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            ft.Divider(height=30, color="transparent"),
                            ft.ElevatedButton(
                                "Exit Presentation",
                                icon=ft.Icons.EXIT_TO_APP,
                                on_click=lambda _: None,  # TODO: Add exit presentation logic
                                style=ft.ButtonStyle(
                                    color="white",
                                    bgcolor="#D32F2F",
                                    padding=20,
                                ),
                                width=250,
                                height=60,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        expand=True,
                    ),
                    padding=20,
                    expand=True,
                ),
            ],
            vertical_alignment=ft.MainAxisAlignment.START,
        )
    
    # Navigation function
    def route_change(route):
        page.views.clear()
        if page.route == "/":
            page.views.append(show_main_page())
        elif page.route == "/connect":
            page.views.append(show_connect_page())
        elif page.route == "/sound":
            page.views.append(show_sound_page())
        elif page.route == "/presentation":
            page.views.append(show_presentation_page())
        page.update()
    
    def navigate_to(route):
        page.route = route
        route_change(route)
    
    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.route = top_view.route
        page.update()
    
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route or "/")

# Run the app
ft.app(target=main)
