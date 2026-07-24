import os
import yt_dlp

from settings import DOWNLOAD_DIR


FFMPEG_PATH = r"C:\ffmpeg\bin"


class Downloader:


    def __init__(self):

        self.output_path = DOWNLOAD_DIR



    def download(
        self,
        url,
        format_id,
        callback
    ):


        def progress_hook(data):


            if data["status"] == "downloading":


                downloaded = data.get(
                    "downloaded_bytes",
                    0
                )


                total = (
                    data.get("total_bytes")
                    or
                    data.get("total_bytes_estimate")
                    or 0
                )


                percent = 0


                if total:

                    percent = downloaded / total



                speed = data.get(
                    "speed"
                )


                eta = data.get(
                    "eta"
                )


                callback({

                    "type":
                    "progress",

                    "percent":
                    percent,

                    "speed":
                    f"{speed / 1024 / 1024:.2f} MB/s"
                    if speed else "",

                    "eta":
                    eta if eta else ""

                })



            elif data["status"] == "finished":


                callback({

                    "type":
                    "finished",

                    "message":
                    "Download completed ✓"

                })



        options = {


            "format":
            format_id,


            "outtmpl":
            os.path.join(
                self.output_path,
                "%(title)s.%(ext)s"
            ),


            "ffmpeg_location":
            FFMPEG_PATH,


            "merge_output_format":
            "mp4",


            "progress_hooks":
            [
                progress_hook
            ],


            # جلوگیری از خطاهای 403
            "http_headers":
            {
                "User-Agent":
                "Mozilla/5.0"
            },


            # تلاش مجدد
            "retries":
            10,


            "fragment_retries":
            10,


            "continuedl":
            True,

        }



        try:


            with yt_dlp.YoutubeDL(options) as ydl:


                ydl.download(
                    [
                        url
                    ]
                )



        except Exception as e:


            callback({

                "type":
                "error",

                "message":
                str(e)

            })