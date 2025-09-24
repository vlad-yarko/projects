from pyrogram import Client

from src.telegram.config import API_ID, API_HASH
from src.telegram.api_dir.handlers.zyscel_d.zyscel_h import reg_z
from src.telegram.api_dir.handlers.casual_italy_h.ci_h import reg_c
from src.telegram.api_dir.handlers.keshkatura.keshkatura_h import reg_k


# tg_parser = Client(
#     name="my_app",
#     api_hash=API_HASH,
#     api_id=API_ID
# )


tg_parser = Client(
    name="my_app",
    api_hash='6e5d9a7b8f0663e2c9e3d97bb25a3f26',
    api_id=API_ID
)


reg_z(tg_parser)
reg_c(tg_parser)
reg_k(tg_parser)
