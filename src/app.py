import customtkinter as ctk
from tkinter import filedialog
import threading

from settings import APP_NAME, VERSION, DOWNLOAD_DIR
from downloader import Downloader


class YouTubeDownApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(
            f"{APP_NAME} v{VERSION}"
        )

        self.geometry(
            "900x650"
        )

        self.resizable(
            False,
            False
        )


        ctk.set_appearance_mode(
            "dark"
        )

        ctk.set_default_color_theme(
            "blue"
        )


        self.download_path = DOWNLOAD_DIR

        self.downloader = Downloader()

        self.create_ui()



    def create_ui(self):


        self.title_label = ctk.CTkLabel(
            self,
            text="▶ YouTube Down",
            font=(
                "Arial",
                38,
                "bold"
            )
        )

        self.title_label.pack(
            pady=30
        )


        self.url_entry = ctk.CTkEntry(
            self,
            width=700,
            height=45,
            placeholder_text="Paste YouTube URL"
        )

        self.url_entry.pack(
            pady=15
        )


        self.quality_box = ctk.CTkComboBox(
            self,
            values=[
                "Best Quality",
                "1080p",
                "720p",
                "480p",
                "360p",
                "MP3 Audio"
            ],

            width=300
        )

        self.quality_box.set(
            "Best Quality"
        )

        self.quality_box.pack(
            pady=10
        )


        self.folder_button = ctk.CTkButton(
            self,
            text="Choose Folder",
            command=self.choose_folder
        )

        self.folder_button.pack(
            pady=10
        )


        self.path_label = ctk.CTkLabel(
            self,
            text=self.download_path
        )

        self.path_label.pack()



        self.download_button = ctk.CTkButton(
            self,
            text="START DOWNLOAD",
            width=300,
            height=50,
            command=self.start_download
        )

        self.download_button.pack(
            pady=25
        )



        self.progress = ctk.CTkProgressBar(
            self,
            width=700
        )

        self.progress.set(
            0
        )

        self.progress.pack(
            pady=10
        )



        self.status = ctk.CTkLabel(
            self,
            text="Ready..."
        )

        self.status.pack(
            pady=20
        )




    def choose_folder(self):

        folder = filedialog.askdirectory()


        if folder:

            self.download_path = folder

            self.downloader.output_path = folder


            self.path_label.configure(
                text=folder
            )



    def start_download(self):

        url = self.url_entry.get()

        quality = self.quality_box.get()


        if not url:

            self.status.configure(
                text="Please enter URL"
            )

            return



        self.download_button.configure(
            state="disabled"
        )


        thread = threading.Thread(

            target=self.run_download,

            args=(
                url,
                quality
            )

        )


        thread.start()



    def run_download(
        self,
        url,
        quality
    ):


        self.downloader.download(

            url,

            quality,

            self.update_status

        )


        self.download_button.configure(
            state="normal"
        )



    def update_status(
        self,
        text
    ):


        self.status.configure(
            text=text
        )