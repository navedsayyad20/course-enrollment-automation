from pages.admin_page import AdminPage

def test_admin(page):
    admin = AdminPage(page)

    admin.add_course()
    admin.delete_course()