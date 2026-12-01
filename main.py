import flet as ft
from storage import load_data, save_cats, save_notes
from search_view import build_search_view

BG_DARK, BTN_DARK = "#252525", "#3B3B3B"
PASTELS = ["#FD99FF", "#FF9E9E", "#91F48F", "#FFF599", "#9EFFFF", "#B69CFF"]

def main(page: ft.Page):
    page.title = "Notes"
    page.bgcolor = BG_DARK
    page.window.width = 400
    page.window.height = 780
    page.padding = 0

    cats, notes = load_data()
    state = {"cat": None, "color": PASTELS}
    list_col = ft.Column(spacing=16, scroll=ft.ScrollMode.AUTO, expand=True)
    cat_input = ft.TextField(hint_text="Category name...", color="white", border_color="white", autofocus=True)
    color_row = ft.Row(spacing=10)

    def render_colors():
        color_row.controls = [
            ft.Container(
                width=32, height=32, border_radius=16, bgcolor=c,
                border=ft.Border.all(3, "white") if state["color"] == c else None,
                on_click=lambda e, col=c: (state.update(color=col), render_colors(), page.update())
            ) for c in PASTELS
        ]

    def add_category(e):
        name = cat_input.value.strip()
        if name and name not in cats:
            cats[name] = state["color"]
            save_cats(cats)
            cat_input.value = ""
            dialog.open = False
            show_categories()

    def delete_category(name):
        if len(cats) > 1:
            del cats[name]
            save_cats(cats)
            show_categories()

    dialog = ft.AlertDialog(
        bgcolor=BTN_DARK,
        title=ft.Text("New Category", color="white", weight=ft.FontWeight.BOLD),
        content=ft.Column(tight=True, spacing=14, controls=[cat_input, ft.Text("Pick card color:", color="#CCCCCC", size=13), color_row]),
        actions=[
            ft.TextButton("Cancel", on_click=lambda e: (setattr(dialog, "open", False), page.update())),
            ft.FilledButton("Add", bgcolor="white", color="black", on_click=add_category),
        ],
    )

    def open_dialog(e):
        render_colors()
        page.overlay[:] = [dialog]
        dialog.open = True
        page.update()

    def show_categories(e=None):
        state["cat"] = None
        list_col.controls.clear()
        for name, color in cats.items():
            cnt = sum(1 for n in notes if n["category"] == name)
            del_btn = ft.IconButton(icon=ft.Icons.CLOSE, icon_size=18, icon_color="#252525", on_click=lambda e, c=name: delete_category(c)) if len(cats) > 1 else ft.Container()
            list_col.controls.append(
                ft.Container(
                    padding=ft.Padding.only(left=24, right=10, top=22, bottom=22), bgcolor=color, border_radius=14,
                    on_click=lambda e, c=name: show_titles(c),
                    content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                        ft.Column(spacing=4, expand=True, controls=[
                            ft.Text(name, size=20, weight=ft.FontWeight.W_500, color="#1A1A1A"),
                            ft.Text(f"{cnt} note{'s' if cnt != 1 else ''}", size=13, color="#333333"),
                        ]),
                        del_btn,
                    ]),
                )
            )
        page.floating_action_button = ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor="#1A1A1A", foreground_color="white", shape=ft.CircleBorder(), on_click=open_dialog)
        page.controls[:] = [ft.Container(expand=True, padding=24, content=ft.Column(spacing=22, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                ft.Text("Notes", size=34, weight=ft.FontWeight.BOLD, color="white"),
                ft.Row(spacing=12, controls=[
                    ft.Container(width=42, height=42, bgcolor=BTN_DARK, border_radius=12, alignment=ft.Alignment.CENTER, on_click=lambda e: build_search_view(page, cats, notes, state, show_categories, show_note_editor), content=ft.Icon(ft.Icons.SEARCH, color="white", size=20)),
                    ft.Container(width=42, height=42, bgcolor=BTN_DARK, border_radius=12, alignment=ft.Alignment.CENTER, content=ft.Icon(ft.Icons.INFO_OUTLINE, color="white", size=20)),
                ]),
            ]),
            list_col,
        ]))]
        page.update()

    def delete_note(idx):
        notes.pop(idx)
        save_notes(notes)
        show_titles(state["cat"])

    def show_titles(cat_name):
        state["cat"] = cat_name
        card_color = cats.get(cat_name, "#FD99FF")
        list_col.controls.clear()
        for i, n in enumerate(notes):
            if n["category"] == cat_name:
                list_col.controls.append(
                    ft.Container(
                        padding=ft.Padding.only(left=24, right=10, top=20, bottom=20), bgcolor=card_color, border_radius=14,
                        on_click=lambda e, idx=i: show_note_editor(idx),
                        content=ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                            ft.Text(n["title"], size=19, weight=ft.FontWeight.W_500, color="#1A1A1A", expand=True),
                            ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_size=20, icon_color="#1A1A1A", on_click=lambda e, idx=i: delete_note(idx)),
                        ]),
                    )
                )
        if not list_col.controls:
            list_col.controls.append(ft.Text("No notes here yet. Tap + to create one.", color="#AAAAAA", size=15))

        page.floating_action_button = ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor="#1A1A1A", foreground_color="white", shape=ft.CircleBorder(), on_click=lambda e: show_note_editor(None))
        page.controls[:] = [ft.Container(expand=True, padding=24, content=ft.Column(spacing=20, controls=[
            ft.Row(spacing=14, controls=[
                ft.Container(width=42, height=42, bgcolor=BTN_DARK, border_radius=12, alignment=ft.Alignment.CENTER, on_click=show_categories, content=ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW, color="white", size=18)),
                ft.Text(cat_name, size=28, weight=ft.FontWeight.BOLD, color="white", expand=True),
            ]),
            list_col,
        ]))]
        page.update()

    def show_note_editor(idx):
        is_new = idx is None
        title_in = ft.TextField(
            value="" if is_new else notes[idx]["title"], hint_text="Title", hint_style=ft.TextStyle(color="#777777"),
            border=ft.InputBorder.NONE, color="white", text_size=26, text_style=ft.TextStyle(weight=ft.FontWeight.BOLD), autofocus=is_new,
        )
        body_in = ft.TextField(
            value="" if is_new else notes[idx]["body"], hint_text="Type something...", hint_style=ft.TextStyle(color="#777777"),
            border=ft.InputBorder.NONE, color="#E0E0E0", text_size=17, multiline=True, expand=True,
        )

        async def copy_action(e):
            full_text = f"{title_in.value.strip()}\n\n{body_in.value.strip()}".strip()
            if full_text:
                await ft.Clipboard().set(full_text)
                page.show_dialog(ft.SnackBar(ft.Text("Copied to clipboard!"), bgcolor="#3B3B3B"))

        def save_action(e):
            if title_in.value.strip():
                if is_new:
                    notes.insert(0, {"title": title_in.value.strip(), "body": body_in.value.strip(), "category": state["cat"]})
                else:
                    notes[idx]["title"] = title_in.value.strip()
                    notes[idx]["body"] = body_in.value.strip()
                save_notes(notes)
                show_titles(state["cat"])

        page.floating_action_button = None
        page.controls[:] = [ft.Container(expand=True, padding=24, content=ft.Column(spacing=16, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                ft.Container(width=42, height=42, bgcolor=BTN_DARK, border_radius=12, alignment=ft.Alignment.CENTER, on_click=lambda e: show_titles(state["cat"]), content=ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW, color="white", size=18)),
                ft.Row(spacing=10, controls=[
                    ft.Container(width=42, height=42, bgcolor=BTN_DARK, border_radius=12, alignment=ft.Alignment.CENTER, tooltip="Copy note", on_click=copy_action, content=ft.Icon(ft.Icons.CONTENT_COPY, color="white", size=18)),
                    ft.Container(padding=ft.Padding.symmetric(horizontal=18, vertical=10), bgcolor=BTN_DARK, border_radius=12, on_click=save_action, content=ft.Text("Save", color="white", weight=ft.FontWeight.BOLD)),
                ]),
            ]),
            title_in,
            body_in,
        ]))]
        page.update()

    show_categories()

ft.run(main)
