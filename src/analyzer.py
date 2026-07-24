import yt_dlp


class Analyzer:

    def __init__(self):

        self.options = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
        }


    def analyze(self, url):

        try:

            with yt_dlp.YoutubeDL(self.options) as ydl:

                info = ydl.extract_info(
                    url,
                    download=False
                )


            video_formats = []
            audio_formats = []


            for f in info.get("formats", []):

                vcodec = f.get("vcodec")
                acodec = f.get("acodec")
                height = f.get("height")


                # فقط ویدئو
                if (
                    vcodec != "none"
                    and height
                ):

                    video_formats.append(f)


                # فقط صدا
                if (
                    acodec != "none"
                    and vcodec == "none"
                ):

                    audio_formats.append(f)



            best_audio = None


            if audio_formats:

                best_audio = max(
                    audio_formats,
                    key=lambda x:
                    x.get("abr") or 0
                )



            results = []


            used = set()


            for video in video_formats:


                height = video.get("height")


                if height >= 4320:
                    quality = "8K"

                elif height >= 2160:
                    quality = "4K"

                elif height >= 1440:
                    quality = "2K"

                elif height >= 1080:
                    quality = "1080p"

                elif height >= 720:
                    quality = "720p"

                elif height >= 480:
                    quality = "480p"

                else:
                    continue



                video_id = video.get(
                    "format_id"
                )


                format_id = video_id


                if best_audio:

                    format_id += "+" + best_audio.get(
                        "format_id"
                    )



                key = (
                    quality,
                    video.get("width")
                )


                if key in used:
                    continue


                used.add(key)



                results.append({

                    "id":
                        format_id,


                    "quality":
                        quality,


                    "resolution":
                        f"{video.get('width')}x{height}",


                    "fps":
                        video.get("fps"),


                    "filesize":
                        video.get("filesize")

                })



            results.sort(
                key=lambda x:
                int(
                    x["resolution"]
                    .split("x")[1]
                ),
                reverse=True
            )



            return {

                "title":
                    info.get("title"),


                "channel":
                    info.get("channel"),


                "thumbnail":
                    info.get("thumbnail"),


                "formats":
                    results

            }



        except Exception as e:

            return {

                "error":
                    str(e)

            }