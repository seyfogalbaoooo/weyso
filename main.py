# ==================================================
# Proje Adı   : Puantaj ve Maaş Takip Sistemi
# Geliştirici : Seyfullah
# Kullanıcı   : seyfogaliba.lettop
# Tarih       : 2026
# Not         : Bu yazılım Seyfullah tarafından geliştirilmiştir.
# ==================================================


from database import create_tables, sirket_var_mi

create_tables()

if sirket_var_mi():
    from login import LoginWindow
    LoginWindow()
else:
    from register import RegisterWindow
    RegisterWindow()