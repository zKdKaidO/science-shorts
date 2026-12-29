"""Science Shorts V3. Editorial workflow, independent of the renderer."""
import re
import unicodedata

WORKFLOW = "v3"
PROPOSAL_FILE = re.compile(r"de_xuat_v3_[0-9]{4}-[0-9]{2}-[0-9]{2}\.md")
STYLES = (
    "intuition-trap", "everyday-mystery", "hidden-connection", "what-if",
    "survival-story", "hidden-danger", "build-from-scratch",
)

ADDRESS_RULE = (
    "Trò chuyện ngang hàng. Khi cần, xưng “mình”, gọi người xem là “bạn”. "
    "Lược đại từ khi câu tự nhiên hơn. Cấm dùng từ “thầy” và cách gọi “em”, “các em” "
    "trong tiêu đề, các góc kể, câu mở, lời đọc, phụ đề và chữ trên hình. "
    "Các danh từ “trẻ em”, “em bé” vẫn dùng được khi nói về đối tượng quan sát. "
    "Giữ cách xưng hô này cả khi bản cũ hoặc ví dụ có cách nói khác.\n"
)


def uses_classroom_address(text):
    """Catch forms of address, preserving the nouns in e.g. “vì sao em bé hay nấc?”."""
    plain = " ".join(unicodedata.normalize("NFC", text).casefold().split())
    # In “em bé hơn bạn”, bé can be a comparative adjective, so flag ambiguous cases.
    plain = re.sub(r"\b(?:trẻ em|em bé(?! hơn\b))\b", " ", plain)
    return bool(re.search(r"\b(?:thầy|em)\b", plain))
