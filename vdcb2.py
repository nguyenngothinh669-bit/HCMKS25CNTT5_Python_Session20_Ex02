player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi: Thiếu trường MMR (Gây IndexError)
    ("Optimus", 100, "N/A"),   # Lỗi: Trường MMR không phải là số (Gây ValueError)
    ("Archie", 110, 2200)     # Tuyển thủ phía sau để chứng minh hệ thống không bị sập
]

def calculate_bonus(matches: int,mmr:int)-> float:
    return (matches * 10) + (mmr * 0.5)  

def process_end_of_season_bonus(records: list): 
    print("--- BẢNG TÍNH THƯỞNG RP ---") 
    
    for record in records:
        try: 
            player_name = record[0]
            matches = record[1]
            mmr_raw = record[2] 
            
            mmr = int(mmr_raw) 
            bonus_rp = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp:.1f} RP") 
        except IndexError:
            name = record[0] if len(record) > 0 else "Ẩn danh" 
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue 
        except ValueError:
            print(f"{player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  
        
if __name__ == "__main__":
    process_end_of_season_bonus(player_records) 