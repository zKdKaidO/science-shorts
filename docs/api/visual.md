# 03 · API dành cho scene

Import từ `core.visual`. Chạy từ gốc repo, dùng môi trường Python hiện có. Không import từ đường dẫn Visual Lab.

~~~python
from core.visual import vector_layer, display_space
from examples.visual03a import car

def scene(img, add, t, duration):
    display_space(img)
    with vector_layer(img, (540, 960)) as pen:
        car.draw(pen, t)
~~~

Trong một cảnh thông thường, bỏ display_space để trộn cùng đồ họa cũ. Xem `projects/template/scenes/`. Mẫu surface ở `examples/visual03a/fish.py`. Kiểm tra điểm neo, độ rộng, chiều và lỗi ở `tests/test_visual03a.py`.

## Hình học và chuyển động

- `bezier(controls,t)` dùng de Casteljau cho ≥2 điểm cùng chiều, t là số hoặc mảng, khoảng thông thường 0..1, ngoài khoảng sẽ ngoại suy. `spline(points,n=8)` nội suy Catmull–Rom theo đoạn, xy hữu hạn, dùng n≥2 để có cả hai đầu.
- `path(nodes)` bắt đầu bằng xy, tiếp theo xy, (cx,cy,x,y) hoặc (cx1,cy1,cx2,cy2,x,y). Mỗi đoạn cong thêm 22 mẫu. `fill(nodes)` trả tam giác N×2 cho một biên khép kín ngầm, chấp nhận cả hai chiều. Dùng đa giác đơn lõm hoặc lồi. Không hỗ trợ lỗ hay tự giao tùy ý. Biên phẳng có thể cho diện tích 0.
- `strip(p,width)` dùng ≥2 điểm xy và bề rộng toàn phần không âm, một số hoặc một giá trị cho từng mẫu. Không tự nối hai đầu. Tránh điểm lặp và cua ngược đột ngột.
- `grid(nx,ny)` trả u,v,index tam giác uint32 với số ô nguyên dương và tích ≤2 triệu. `ribbon(left,right,bend=0,size=(96,48))` cần hai đường điều khiển xyz. `loft(profile,solid)` lấy ba mảng upper,lower,width từ profile(u), trả lưới xyzuv và index. solid điều khiển tiết diện, không bật depth. Phân biệt với geometry.hinh_hoc.loft.
- `scene_time(row,seconds)` trả giây animation và thời lượng tham chiếu. Renderer đã chuyển đổi khi gọi scene nên dùng trực tiếp t. `ease(t,a,b)` là smoothstep của seg, `tween(u,t0,dur,v0,v1,ease=out_cubic)` dùng thời lượng. `cycle(t,period,phase=0)` trả pha theo vòng [0,1), period dương. `deform(points,t,field)` gọi field(bản_sao,t), trả tọa độ hữu hạn N×2 hoặc N×3 giữ nguyên shape. Các tham số sai kích thước hoặc không hợp lệ bị từ chối theo kiểm tra từng hàm.

## Bút, màu và bố cục

`vector_layer(layer,viewbox=(1080,1920))` là context manager. Trục x sang phải, y xuống dưới, gốc trên trái. Scale riêng hai trục theo viewbox. Gọi từng khối theo thứ tự lớp từ sau ra trước. Nếu lỗi trước khi thoát khối thì không ghi batch.

| Phương thức bút | Ý nghĩa |
|---|---|
| `group(x=0,y=0,r=0,s=1,sy=None,anchor=(0,0))` | with lồng nhau. Đưa anchor cục bộ đến (x,y) của cha, xoay radian dương thuận kim đồng hồ. sy mặc định bằng s |
| `shape(c,*pts,a=1,k=0)` | Tô biên theo cú pháp path |
| `line(c,w,*pts,a=1)` | Nét dày w như strip |
| `rect(c,x,y,w,h,a=1,k=0)` | Gốc góc trên trái, rộng và cao theo trục cục bộ |
| `oval(c,x,y,rx,ry=None,a=1,k=0)` | Tâm x,y và hai bán kính, ry mặc định bằng rx |
| `paint(p,c,a=1,k=0)` | Tam giác xy dạng mảng NumPy (3N,2), đã chia lưới |

c là một đến ba mã RRGGBB phân tách bằng dấu / như `fef0a4/ffac42/80331a`. a≤0 bỏ qua, a>1 giới hạn ở 1. k=0 dọc, 1 ngang, 2 xuyên tâm, 3 giảm alpha hướng tâm cho bóng mềm, 4 hạt thủ tục theo màn hình. UV theo hộp cục bộ trước transform. Không nhận CSS hoặc đường SVG tùy ý.

## 3D và surface nâng cao

Dùng `look_at(eye,target,fov=40.0,roll=0.0,sx=0.0,sy=0.0)` với eye khác target. `Mesh3D(cam,fog0=12.0,fog1=60.0,anh_sang=None)`, `lighting(mesh,rig,**options)` nhận tên như studio hoặc BoDen, khôi phục mesh.den khi thoát. `vat_lieu(ten_hoac_vl,**chinh)`, VatLieu và Den là API production. Ví dụ thực tế trong fixture hybrid

~~~python
from core.visual import Mesh3D, look_at, lighting
from geometry.hinh_hoc import sphere_mesh

def record(img):
    mesh = Mesh3D(look_at((0, 0, 8), (0, 0, 0)))
    with lighting(mesh, "studio"):
        mesh.draw(sphere_mesh(.8, 64), vat_lieu="thep_toi")
    mesh.flush(img)
~~~

`Surface(fragment,vertex="",mesh=None)` tạo tài nguyên CPU bất biến, mặc định tam giác toàn màn hình với uv. Cung cấp cả vertex và mesh=(xyzuv,indices) khi dùng mặt chỉ mục. `surface(layer,resource,**uniforms)` ghi một lượt vẽ. GLSL 330 bắt đầu #version 330, nhận point vec3 và param vec2 đang hoạt động trên lưới, xuất đúng `out vec4 f;` sRGB chưa nhân alpha, có thể dùng `#include kit`. Shader cần giữ phép đổi màu hoạt động. Truyền đủ mọi uniform đang hoạt động mỗi lượt, scalar hoặc tuple số hữu hạn, uniform bị compiler loại bỏ được bỏ qua. Thiếu uniform sẽ lỗi khi vẽ. Chỉ dùng nguồn tin cậy. Không dùng sampler ngoài hoặc khai báo trùng visualDisplay, visualResult, visualMain, lin, srgb. API này còn thử nghiệm.
