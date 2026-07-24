import threading
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
from io import BytesIO
import urllib.request

from analyzer import Analyzer
from downloader import Downloader


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class YouTubeDownApp(ctk.CTk):


    def __init__(self):

        super().__init__()

        self.title("YouTube Down v3")

        self.geometry("950x750")


        self.analyzer = Analyzer()

        self.downloader = Downloader()


        self.video_data = None

        self.format_map = {}

        self.thumbnail_image = None


        self.create_ui()



    def create_ui(self):


        self.url_entry = ctk.CTkEntry(
            self,
            width=750,
            height=40,
            placeholder_text="Paste YouTube URL"
        )

        self.url_entry.pack(
            pady=20
        )



        self.analyze_button = ctk.CTkButton(
            self,
            text="Analyze",
            command=self.analyze
        )

        self.analyze_button.pack()



        self.thumbnail_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.thumbnail_label.pack(
            pady=15
        )



        self.info_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial",16)
        )

        self.info_label.pack()



        self.quality_box = ctk.CTkComboBox(
            self,
            width=350,
            values=[],
            command=self.show_size
        )

        self.quality_box.pack(
            pady=15
        )



        self.size_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.size_label.pack()



        self.download_button = ctk.CTkButton(
            self,
            text="Download",
            command=self.download
        )

        self.download_button.pack(
            pady=15
        )



        self.progress = ctk.CTkProgressBar(
            self,
            width=700
        )

        self.progress.set(0)

        self.progress.pack(
            pady=20
        )



        self.status = ctk.CTkLabel(
            self,
            text=""
        )

        self.status.pack()



    def analyze(self):


        url = self.url_entry.get()


        if not url:

            messagebox.showwarning(
                "Error",
                "Enter URL"
            )

            return


        self.status.configure(
            text="Analyzing..."
        )


        threading.Thread(
            target=self.run_analyze,
            args=(url,),
            daemon=True
        ).start()



    def run_analyze(self,url):


        data = self.analyzer.analyze(
            url
        )


        self.after(
            0,
            lambda:
            self.show_result(data)
        )



    def show_result(self,data):


        if "error" in data:

            messagebox.showerror(
                "Error",
                data["error"]
            )

            return



        self.video_data = data



        self.info_label.configure(
            text=
            f"{data.get('title')}\n"
            f"{data.get('channel')}"
        )



        self.load_thumbnail(
            data.get("thumbnail")
        )



        qualities = []


        self.format_map = {}



        for f in data["formats"]:


            text = (
                f"{f['quality']} "
                f"{f['resolution']}"
            )


            if text not in qualities:

                qualities.append(text)

                self.format_map[text] = f



        self.quality_box.configure(
            values=qualities
        )



        if qualities:

            self.quality_box.set(
                qualities[0]
            )

            self.show_size(
                qualities[0]
            )


        self.status.configure(
            text="Ready"
        )



    def load_thumbnail(self,url):


        if not url:

            return


        try:

            raw = urllib.request.urlopen(
                url
            ).read()


            image = Image.open(
                BytesIO(raw)
            )


            image.thumbnail(
                (320,180)
            )


            self.thumbnail_image = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=image.size
            )


            self.thumbnail_label.configure(
                image=self.thumbnail_image
            )


        except:

            pass



    def show_size(self,value):


        if value not in self.format_map:

            return


        data = self.format_map[value]


        size = (
            data.get("filesize")
            or
            data.get("filesize_approx")
        )


        if size:

            mb = round(
                size / 1024 / 1024,
                2
            )


            self.size_label.configure(
                text=f"Size: {mb} MB"
            )


        else:

            self.size_label.configure(
                text="Size: unknown"
            )



    def download(self):


        selected = self.quality_box.get()


        if selected not in self.format_map:

            return



        url = self.url_entry.get()


        format_id = self.format_map[selected]["id"]


        self.progress.set(
            0
        )


        self.status.configure(
            text="Downloading..."
        )



        threading.Thread(

            target=self.downloader.download,

            args=(

                url,

                format_id,

                self.update_status

            ),

            daemon=True

        ).start()



    def update_status(self,data):


        def update():


            if data["type"] == "progress":


                self.progress.set(
                    data["percent"]
                )


                self.status.configure(

                    text=
                    f"Speed: {data['speed']}   "
                    f"ETA: {data['eta']}"

                )



            elif data["type"] == "finished":


                self.progress.set(
                    1
                )


                self.status.configure(
                    text=data["message"]
                )



            elif data["type"] == "error":


                self.status.configure(
                    text=data["message"]
                )



        self.after(
            0,
            update
        )