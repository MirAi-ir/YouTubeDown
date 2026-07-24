import os
import yt_dlp

from settings import DOWNLOAD_DIR, FFMPEG_PATH


class Downloader:


    def __init__(self):

        self.output_path = DOWNLOAD_DIR



    def download(self, url, quality, callback):


        def progress_hook(data):

            if data["status"] == "downloading":

                percent = data.get(
                    "_percent_str",
                    ""
                )

                speed = data.get(
                    "_speed_str",
                    ""
                )

                callback(
                    f"Downloading {percent} | {speed}"
                )


            elif data["status"] == "finished":

                callback(
                    "Download completed ✓"
                )



        options = {

            "outtmpl": os.path.join(
                self.output_path,
                "%(title)s.%(ext)s"
            ),

            "progress_hooks": [
                progress_hook
            ],

            "noplaylist": True,

            "ffmpeg_location": FFMPEG_PATH,

        }



        if quality == "MP3 Audio":

            options.update({

                "format":
                    "bestaudio/best",


                "postprocessors":
                [
                    {
                        "key":
                        "FFmpegExtractAudio",

                        "preferredcodec":
                        "mp3",

                        "preferredquality":
                        "192",
                    }
                ]

            })


        else:

            # فعلاً برای تست پایدار
            # بدون نیاز به merge

            options["format"] = (
                "best"
            )



        try:

            with yt_dlp.YoutubeDL(options) as ydl:

                ydl.download(
                    [
                        url
                    ]
                )


        except Exception as error:

            callback(
                f"Error: {error}"
            )