import io,json,zipfile
class ExportService:
    def build(self,assignments):
        stream=io.BytesIO()
        with zipfile.ZipFile(stream,"w",zipfile.ZIP_DEFLATED) as archive:
            for item in assignments:
                archive.writestr(str(item["id"])+"/assignment.json",json.dumps(item,default=str,indent=2))
        return stream.getvalue()
