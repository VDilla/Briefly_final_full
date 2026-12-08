def make_pdf(title,lines):
    """Minimal text-only PDF 1.4 writer without additional dependencies."""
    def esc(value):
        return str(value).replace("\\","\\\\").replace("(","\\(").replace(")","\\)").encode("latin-1","replace").decode("latin-1")
    commands=["BT","/F1 12 Tf","50 790 Td"]
    for i,line in enumerate([title,""]+list(lines)):
        if i: commands.append("0 -18 Td")
        commands.append(f"({esc(line)}) Tj")
    commands.append("ET")
    stream="\n".join(commands).encode("latin-1","replace")
    objects=[
      b"<< /Type /Catalog /Pages 2 0 R >>",
      b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
      b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
      b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
      b"<< /Length "+str(len(stream)).encode()+b" >>\nstream\n"+stream+b"\nendstream"
    ]
    output=bytearray(b"%PDF-1.4\n"); offsets=[0]
    for index,obj in enumerate(objects,1):
        offsets.append(len(output)); output.extend(f"{index} 0 obj\n".encode()); output.extend(obj); output.extend(b"\nendobj\n")
    xref=len(output); output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]: output.extend(f"{offset:010d} 00000 n \n".encode())
    output.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode())
    return bytes(output)
