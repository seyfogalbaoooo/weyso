import customtkinter as ctk
from tkinter import messagebox
import hashlib

from database import get_connection, sirket_var_mi


class LoginWindow:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.app = ctk.CTk()
        self.app.title("Giriş Yap")
        self.app.geometry("500x520")

        baslik = ctk.CTkLabel(
            self.app,
            text="Puantaj Sistemi",
            font=("Arial", 26, "bold")
        )
        baslik.pack(pady=30)

        self.kullanici = ctk.CTkEntry(
            self.app,
            placeholder_text="Kullanıcı Adı",
            width=260
        )
        self.kullanici.pack(pady=10)

        self.sifre = ctk.CTkEntry(
            self.app,
            placeholder_text="Şifre",
            show="*",
            width=260
        )
        self.sifre.pack(pady=10)

        giris_btn = ctk.CTkButton(
            self.app,
            text="Giriş Yap",
            height=40,
            width=260,
            command=self.giris_yap
        )
        giris_btn.pack(pady=12)

        kayit_btn = ctk.CTkButton(
            self.app,
            text="Kayıt Ol / İlk Kurulum",
            height=40,
            width=260,
            command=self.kayit_ol
        )
        kayit_btn.pack(pady=8)

        cikis_btn = ctk.CTkButton(
            self.app,
            text="Programdan Çık",
            height=40,
            width=260,
            fg_color="#8B0000",
            hover_color="#B22222",
            command=self.app.destroy
        )
        cikis_btn.pack(pady=8)

        bilgi = ctk.CTkLabel(
            self.app,
            text="Yeni şirket kurulumu için eski database/puantaj.db dosyası silinmelidir proje seyfullah tarafından hazırlanmıştır.",
            font=("Arial", 12),
            wraplength=350
        )
        bilgi.pack(pady=15)

        self.app.mainloop()

    def giris_yap(self):

        kullanici = self.kullanici.get().strip()
        sifre = self.sifre.get()

        if not kullanici or not sifre:
            messagebox.showerror(
                "Hata",
                "Kullanıcı adı ve şifre giriniz."
            )
            return

        sifre_hash = hashlib.sha256(
            sifre.encode()
        ).hexdigest()

        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            """
            SELECT kullanici_adi, yetki
            FROM kullanicilar
            WHERE kullanici_adi=? AND sifre_hash=?
            """,
            (kullanici, sifre_hash)
        )

        sonuc = cur.fetchone()

        conn.close()

        if sonuc:

            kullanici_adi = sonuc[0]
            yetki = sonuc[1]

            self.app.destroy()

            from modules.dashboard import DashboardWindow
            DashboardWindow(kullanici_adi, yetki)

        else:
            messagebox.showerror(
                "Hata",
                "Kullanıcı adı veya şifre yanlış."
            )

    def kayit_ol(self):

        if sirket_var_mi():
            messagebox.showwarning(
                "Sistem Zaten Kurulu",
                "Bu bilgisayarda şirket kaydı zaten var.\n\n"
                "Yeni bir şirkete sıfır kurulum yapmak için önce şu dosyayı sil:\n\n"
                "database/puantaj.db\n\n"
                "Sonra programı tekrar açınca kayıt ekranı otomatik gelir."
            )
            return

        self.app.destroy()

        from register import RegisterWindow
        RegisterWindow()