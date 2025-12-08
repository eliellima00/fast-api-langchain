from typing import List
import pandas as pd
from models.schemas import ReservaPedidos


def ExcelToPydanticList(
    path: str,
    sheet_name: str | int = 0
) -> List[ReservaPedidos]:
  
  sheet = pd.read_excel(path, sheet_name=sheet_name, dtype=str)
  sheet = sheet.fillna("") 
  sheet = sheet.replace({"": None})

  reservas: List[ReservaPedidos] = []

  for idx, row in sheet.iterrows():
    try:
      reserva = ReservaPedidos(**row.to_dict())
      reservas.append(reserva)
    except Exception as e:
      print(f"Error na linha {idx + 2}: {e}")
      raise
  
  return reservas
