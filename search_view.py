import flet as ft

BTN_DARK = "#3B3B3B"

def build_search_view(page, cats, notes, state, on_back, on_open_note):
    results_col = ft.Column(spacing=14, scroll=ft.ScrollMode.AUTO, expand=True)

    def run_search(query=""):
        q = query.strip().lower()
        results_col.controls.clear()
        for i, n in enumerate(notes):
            if not q or q in n["title"].lower() or q in n["body"].lower() or q in n["category"].lower():
                card_color = cats.get(n["category"], "#FD99FF")
                results_col.controls.append(
                    ft.Container(
                        padding=ft.Padding.symmetric(horizontal=20, vertical=16),
                        bgcolor=card_color,
                        border_radius=14,
                        on_click=lambda e, idx=i, cat=n["category"]: (state.update(cat=cat), on_open_note(idx)),
                        content=ft.Column(spacing=4, controls=[
                            ft.Text(n["title"], size=18, weight=ft.FontWeight.W_500, color="#1A1A1A"),
                            ft.Text(n["category"], size=12, color="#333333"),
                        ]),
                    )
                )
        if not results_col.controls:
            results_col.controls.append(ft.Text("No matching notes found.", color="#AAAAAA", size=15))
        page.update()

    search_box = ft.TextField(
        hint_text="Search by title, note, or category...",
        hint_style=ft.TextStyle(color="#888888"),
        border=ft.InputBorder.NONE,
        color="white",
        text_size=16,
        autofocus=True,
        expand=True,
        on_change=lambda e: run_search(e.control.value),
    )

    page.floating_action_button = None
    page.controls[:] = [ft.Container(expand=True, padding=24, content=ft.Column(spacing=20, controls=[
        ft.Container(
            padding=ft.Padding.symmetric(horizontal=12, vertical=4),
            bgcolor=BTN_DARK,
            border_radius=14,
            content=ft.Row(spacing=10, controls=[
                ft.IconButton(icon=ft.Icons.ARROW_BACK_IOS_NEW, icon_size=18, icon_color="white", on_click=on_back),
                search_box,
            ]),
        ),
        results_col,
    ]))]
    run_search()
