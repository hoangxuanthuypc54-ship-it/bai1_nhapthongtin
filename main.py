from guizero import App, Text, TextBox, Combo, ButtonGroup, PushButton

app = App(title="Thông tin cá nhân", width=400, height=300)

ho_ten = Text(app, "Họ và tên: ")
ht = TextBox(app, width=20)

lop = Text(app, "Lớp: ")
l = Combo(app, options=["10A", "10B", "10C"])

gioi_tinh = Text(app, "Giới tính: ")
gt = ButtonGroup(app, options=["Nam", "Nữ"], horizontal=True)

def hien_thi():
    ten = ht.value
    lp = l.value
    gtinh = gt.value
    
    ketqua.value = (
        "Vui lòng nhập họ tên"
        if ten == ""
        else f"Họ tên: {ten}\nLớp: {lp}\nGiới tính: {gtinh}"
    )
    
ketqua = PushButton(app, text="Hiển thị", command=hien_thi)

ketqua = Text(app, "")

app.display()