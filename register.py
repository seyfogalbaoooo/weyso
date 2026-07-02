import customtkinter as ctk
from tkinter import filedialog, messagebox
import hashlib
import shutil
import os

from database import get_connection, sirket_var_mi


class RegisterWindow:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        if sirket_var_mi():
            messagebox.showinfo(
                "Bilgi",
                "Bu sistem zaten kurulmuş. Giriş ekranına yönlendiriliyorsunuz."
            )

            from login import LoginWindow
            LoginWindow()
            return

        self.logo_yolu = ""

        self.app = ctk.CTk()
        self.app.title("İlk Kurulum / Kayıt Ol")
        self.app.geometry("600x650")

        baslik = ctk.CTkLabel(
            self.app,
            text="Şirket Kurulumu",
            font=("Arial", 24, "bold")
        )
        baslik.pack(pady=20)

        aciklama = ctk.CTkLabel(
            self.app,
            text="Bu ekran sadece ilk kurulumda açılır.",
            font=("Arial", 14)
        )
        aciklama.pack(pady=5)

        self.sirket_adi = ctk.CTkEntry(
            self.app,
            placeholder_text="Şirket Adı",
            width=300
        )
        self.sirket_adi.pack(pady=10)

        self.logo_btn = ctk.CTkButton(
            self.app,
            text="Logo Seç",
            command=self.logo_sec
        )
        self.logo_btn.pack(pady=10)

        self.logo_label = ctk.CTkLabel(
            self.app,
            text="Logo seçilmedi"
        )
        self.logo_label.pack()

        self.kullanici = ctk.CTkEntry(
            self.app,
            placeholder_text="Admin Kullanıcı Adı",
            width=300
        )
        self.kullanici.pack(pady=10)

        self.sifre = ctk.CTkEntry(
            self.app,
            placeholder_text="Şifre",
            show="*",
            width=300
        )
        self.sifre.pack(pady=10)

        self.sifre2 = ctk.CTkEntry(
            self.app,
            placeholder_text="Şifre Tekrar",
            show="*",
            width=300
        )
        self.sifre2.pack(pady=10)

        kaydet_btn = ctk.CTkButton(
            self.app,
            text="Kayıt Ol / Kurulumu Tamamla",
            height=40,
            command=self.kaydet
        )
        kaydet_btn.pack(pady=20)

        self.app.mainloop()

    def logo_sec(self):

        dosya = filedialog.askopenfilename(
            filetypes=[
                ("PNG", "*.png"),
                ("JPG", "*.jpg"),
                ("JPEG", "*.jpeg")
            ]
        )

        if dosya:
            self.logo_yolu = dosya
            self.logo_label.configure(
                text=os.path.basename(dosya)
            )

    def kaydet(self):

        if sirket_var_mi():
            messagebox.showwarning(
                "Uyarı",
                "Bu sistem zaten kurulmuş. Tekrar kayıt yapılamaz."
            )

            self.app.destroy()

            from login import LoginWindow
            LoginWindow()
            return

        sirket = self.sirket_adi.get().strip()
        kullanici = self.kullanici.get().strip()
        sifre = self.sifre.get()
        sifre2 = self.sifre2.get()

        if not sirket:
            messagebox.showerror("Hata", "Şirket adı giriniz.")
            return

        if not kullanici:
            messagebox.showerror("Hata", "Kullanıcı adı giriniz.")
            return

        if sifre != sifre2:
            messagebox.showerror("Hata", "Şifreler uyuşmuyor.")
            return

        if len(sifre) < 4:
            messagebox.showerror("Hata", "Şifre en az 4 karakter olmalıdır.")
            return

        hedef_logo = ""

        if self.logo_yolu:
            os.makedirs("assets/logos", exist_ok=True)

            hedef_logo = "assets/logos/logo.png"

            shutil.copy(
                self.logo_yolu,
                hedef_logo
            )

        sifre_hash = hashlib.sha256(
            sifre.encode()
        ).hexdigest()

        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO sirket
            (sirket_adi, logo_yolu)
            VALUES (?, ?)
            """,
            (sirket, hedef_logo)
        )

        cur.execute(
            """
            INSERT INTO kullanicilar
            (kullanici_adi, sifre_hash, yetki)
            VALUES (?, ?, ?)
            """,
            (kullanici, sifre_hash, "Admin")
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Başarılı",
            "Kurulum tamamlandı. Şimdi giriş ekranına yönlendiriliyorsunuz."
        )

        self.app.destroy()

        from login import LoginWindow
        LoginWindow()