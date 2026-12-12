F",
        "KV1X00": "EMF6Z",
        "KV2100": "CMAD8",
        "KV2200": "CBSD8",
        "KV2500": "EMF6Z",
        "KV2600": "WRW9F",
        "KV2700": "WRW9F",
        "KV2800": "WQC9F",
        "KV2900": "WQC9F",
        "KV2A00": "EPE6Z",
        "KV2C00": "ECS6Z",
        "KV2E00": "EMF6Z",
        "KV2P00": "CBSD8",
        "KV2R00": "WRP9F",
        "KV2S00": "WRP9F",
        "KV2T00": "EPV6Z",
        "KV2W00": "WWW9F",
        "KV2X00": "EMF6Z",
        "KV3100": "CMAD8",
        "KV3200": "CBSD8",
        "KV3500": "EMF6Z",
        "KV3600": "WRW9F",
        "KV3700": "WRW9F",
        "KV3800": "WQC9F",
        "KV3900": "WQC9F",
        "KV3A00": "EPE6Z",
        "KV3C00": "ECS6Z",
        "KV3E00": "EMF6Z",
        "KV3P00": "CBSD8",
        "KV3R00": "WRP9F",
        "KV3S00": "WRP9F",
        "KV3T00": "EPV6Z",
        "KV3W00": "WWW9F",
        "KV3X00": "EMF6Z",
        "KVAA00": "PAD8P",
        "KVAH00": "PHRD8",
        "KVAR00": "PHRD8",
        "KVT000": "CLOD8",
        "KVT100": "CLOD8",
        "KVT200": "CLOD8",
        "WJ6100": "PLGD8",
        "WS3V00": "EFC6Z",
    }
    result = jc.get(jobcode, "")
    return result


def jobcode_2(jobcode):
    js = {
        "152V00": "SAM8P",
        "1C90V0": "RME6M",
        "1RT0V0": "RHW6M",
        "1S70V0": "RSW6M",
        "1SC0V0": "RSW6M",
        "CG0V00": "ECS6M",
        "EMV100": "EMF6M",
        "EMV200": "EMF6M",
        "EMV300": "EQA6M",
        "EMV500": "CMA8P",
        "JME120": "EMF6M",
        "JME380": "EPV6M",
        "JME3V0": "EPV6M",
        "JSMV00": "CBS8P",
        "KV0B00": "CBS8P",
        "KV0D00": "XDX7L",
        "KV0F00": "PFA8P",
        "KV0I00": "EMF6M",
        "KV0L00": "PIT6M",
        "KV0U00": "EFC6M",
        "KV1100": "CMA8P",
        "KV1200": "CBS8P",
        "KV1500": "EMF6M",
        "KV1600": "WRW9H",
        "KV1700": "WRW9H",
        "KV1800": "WQC9H",
        "KV1900": "WQC9H",
        "KV1A00": "EPE6M",
        "KV1C00": "ECS6M",
        "KV1E00": "EMF6M",
        "KV1P00": "CBS8P",
        "KV1R00": "WRP9H",
        "KV1S00": "WRP9H",
        "KV1T00": "EPV6M",
        "KV1W00": "WWW9H",
        "KV1X00": "EMF6M",
        "KV2100": "CMA8P",
        "KV2200": "CBS8P",
        "KV2500": "EMF6M",
        "KV2600": "WRW9H",
        "KV2700": "WRW9H",
        "KV2800": "WQC9H",
        "KV2900": "WQC9H",
        "KV2A00": "EPE6M",
        "KV2C00": "ECS6M",
        "KV2E00": "EMF6M",
        "KV2P00": "CBS8P",
        "KV2R00": "WRP9H",
        "KV2S00": "WRP9H",
        "KV2T00": "EPV6M",
        "KV2W00": "WWW9H",
        "KV2X00": "EMF6M",
        "KV3100": "CMA8P",
        "KV3200": "CBS8P",
        "KV3500": "EMF6M",
        "KV3600": "WRW9H",
        "KV3700": "WRW9H",
        "KV3800": "WQC9H",
        "KV3900": "WQC9H",
        "KV3A00": "EPE6M",
        "KV3C00": "ECS6M",
        "KV3E00": "EMF6M",
        "KV3P00": "CBS8P",
        "KV3R00": "WRP9H",
        "KV3S00": "WRP9H",
        "KV3T00": "EPV6M",
        "KV3W00": "WWW9H",
        "KV3X00": "EMF6M",
        "KVAA00": "PAD8P",
        "KVAH00": "PHR8P",
        "KVAR00": "PHR8P",
        "KVT000": "CLO8P",
        "KVT100": "CLO8P",
        "KVT200": "CLO8P",
        "WJ6100": "PLG8P",
        "WS3V00": "EFC6M",
    }
    result = js.get(jobcode, "")
    return result


def SubSource(ID):
    ss = {
        "ama": 2440,
        "bm": 2404,
        "giới thiệu": 2142,
        "stb": 2442,
        "anam": 2441,
        "thi nam": 2362,
        "happy": 2363,
        "bk": 2454,
        "3 sao": 2415,
        "gtv": 2367,
        "tự đến": 2143,
        "phi thuong": 2444,
        "greenworld": 2452,
        "topg": 2373,
        "hgp": 2405,
        "校企合作": 2141,
        "mywork": 2140,
        "careerbuilder": 2139,
        "facebook": 2138,
        "others": 2137,
        "careerlink": 2136,
        "thành công": 2414,
        "zalo": 2447,
        "topcv": 2448,
        "ajita": 2455,
        "khôi nguyên":2457,
        "gla":2476,
        "toptech":2479,
        "htd":2482,
        "vin bro":2481,
        "heesung":2483,
        "ajh":2480,
        "nhan duc phat":2485,
        "nhan luc hd":2488,
        "hung anh":2484,
        "diamonds":2491,
        "tam viet":2486,
        "xtechfuture":2490,
        "vtc1":2493,
        "lg":2494,
        "富納人才智聯":2495,
        "tri thuc":2492,
        "bkg":2496,
        "jc":2500,
        "sk":2501,
        "ajita quoc te":2506,
        "hung thinh":2507,
        "topwork":2508,
        "ccm":2512,
        "hlt":2513,
        "song lam":2535,
        "hd ha nam":2536,
        "tmds":2537,
        "hana work":2540,
        "sunflower":2539,
        "giang long":2538,
        "tuan anh connect":2541,
        "sanwa vina":2542,
        "bao chau":2543,
        "tn talent":2544
    }
    ID_lower = ID.lower()
    result = ss.get(ID_lower, " ")
    return result


def main():
    try:
        path = get_script_path()
        dt_time = datetime.now()
        date = dt_time.strftime("%Y%m%d")
        month = dt_time.strftime("%Y%m")
        source_path = f"\\\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc\Danh sách nhận việc DL\Thang {month}\Danh sách nhận việc {date}.xlsx"
        destination_path = path

        shutil.copy(source_path, destination_path)

        print(f"Tệp Danh sách nhận việc {date}.xlsx đã được sao chép thành công!")
        # Load workbooks and define worksheets
        file_thong_tin = load_workbook(f"{path}\\Danh sách nhận việc {date}.xlsx")
        sheet_thong_tin = file_thong_tin["Sheet1"]

        file_0 = load_workbook(f"{path}\\0_PersonData.xlsx")
        sheet_thong_tin_0 = file_0["0_PersonData"]

        file_1 = load_workbook(f"{path}\\1_JobDataEMP.xlsx")
        sheet_thong_tin_1 = file_1["1_JobDataEMP"]

        file_2 = load_workbook(f"{path}\\2_JobDataCWR.xlsx")
        sheet_thong_tin_2 = file_2["2_JobDataCWR"]

        file_3 = load_workbook(f"{path}\\3_WorkSchedule.xlsx")
        sheet_thong_tin_3 = file_3["3_WorkSchedule"]

        file_4 = load_workbook(f"{path}\\4_Badge.xlsx")
        sheet_thong_tin_4 = file_4["4_Badge"]

        file_5 = load_workbook(f"{path}\\5_CreateTimeReporter.xlsx")
        sheet_thong_tin_5 = file_5["5_CreateTimeReporter"]

        file_8 = load_workbook(f"{path}\\8_ContractData.xlsx")
        sheet_thong_tin_8 = file_8["8_ContractData"]

        file_8_1 = load_workbook(f"{path}\\8_EmergencyContact.xlsx")
        sheet_thong_tin_8_1 = file_8_1["8_EmergencyContact"]

        file_9 = load_workbook(f"{path}\\9_Education 01.xlsx")
        sheet_thong_tin_9 = file_9["9_Education"]

        file_9_1 = load_workbook(f"{path}\\9_Education 02.xlsx")
        sheet_thong_tin_9_1 = file_9_1["9_Education"]

        file_11 = load_workbook(f"{path}\\11_PersApplicantInfo.xlsx")
        sheet_thong_tin_11 = file_11["11_PersApplicantInfo"]

        # Define columns mapping for each sheet
        column_thong_tin = {
            "Mã nhân viên": None,
            "Bộ phận": None,
            "Số thẻ": None,
            "Họ tên": None,
            "Số CCCD/CMND": None,
            "Giới tính": None,
            "Độ tuổi": None,
            "Tình trạng hôn nhân": None,
            "Số điện thoại": None,
            "Nhà cung cấp": None,
            "Danh mục giao nhận công nhân": None,
            "Địa chỉ thường trú": None,
            "Ngày cấp CCCD": None,
            "Nơi cấp CCCD": None,
            "Mối quan hệ với người liên lạc khẩn cấp": None,
            "Người liên hệ khẩn cấp": None,
            "Số điện thoại liên hệ khẩn cấp": None,
            "Trình độ học vấn": None,
            "Trường đào tạo và chuyên ngành": None,
            "Dân tộc": None,
            "Tình trạng nhân viên": None,
            "Ngày hợp đồng có hiệu lực": None,
            "Ngày kết thúc hợp đồng": None,
            "Thời gian thử việc": None,
            "Thời gian hợp kết thúc": None,
            "Ngày sinh": None,
            "số tài khoản ngân hàng": None,
            "Số sổ bảo hiểm": None,
            "Người giới thiệu": None,
        }

        column_fill_0 = {
            "Empl ID": None,
            "Date of Birth": None,
            "Birth Location": None,
            "Effective Date": [],
            "Last Name": None,
            "First Name": None,
            "AC Name": None,
            "Marital Status": None,
            "Gender": None,
            "Highest Education Level": None,
            "Birth Country": None,
            "Employee": None,
            "Type of Name": None,
            "Format Using": None,
            "Country": [],
            "National ID Type": None,
            "Address Type": None,
            "Status as of Effective Date": None,
            "Phone Type": None,
            "Email Type": None,
            "Email Address": None,
            "Regulatory Region": None,
            "Ethnic Group": None,
            "Address Line 1": None,
            "NID as Stored": None,
            "Telephone": None,
        }

        column_fill_1 = {
            "Empl ID": None,
            "Empl Record": None,
            "Organizational Relationship": None,
            "Probation Date": None,
            "Position Phone": None,
            "Probation Status": None,
            "Effective Date": None,
            "Effective Sequence": None,
            "Department": None,
            "Job Code": None,
            "Supervisor ID": None,
            "Action": None,
            "Reason Code": None,
            "Location Code": None,
            "Company": None,
            "Holiday Schedule": None,
            "Employee Classification": None,
            "Salary Administration Plan": None,
            "Salary Grade": None,
            "Business Unit": None,
            "Regulatory Region": None,
            "Pay Group": None,
            "Job Indicator": None,
            "Establishment ID": None,
            "Supervisor Level": None,
            "Labor Type": None,
            "Effective Date": None,
            "Benefit Program": None,
        }
        column_fill_2 = {
            "Empl ID": None,
            "Empl Record": None,
            "Organizational Relationship": None,
            "Probation Date": None,
            "Position Phone": None,
            "Probation Status": None,
            "Effective Date": None,
            "Effective Sequence": None,
            "Department": None,
            "Job Code": None,
            "Supervisor ID": None,
            "Action": None,
            "Reason Code": None,
            "Location Code": None,
            "Company": None,
            "Holiday Schedule": None,
            "Employee Classification": None,
            "Salary Administration Plan": None,
            "Salary Grade": None,
            "Business Unit": None,
            "Regulatory Region": None,
            "Pay Group": None,
            "Job Indicator": None,
            "Establishment ID": None,
            "Labor Type": None,
            "Benefit Program": None,
        }
        column_fill_3 = {
            "Empl ID": None,
            "Empl Record": None,
            "Effective Date": None,
            "Schedule Group": None,
            "Schedule ID": None,
        }
        column_fill_4 = {
            "Empl ID": [],
            "Empl Record": None,
            "Badge Type": None,
            "Effective Date": None,
            "Effective Sequence": None,
            "Status as of Effective Date": None,
            "Badge Number": None,
            "Expiration Date": None,
        }
        column_fill_5 = {
            "Empl ID": None,
            "Empl Record": None,
            "Effective Date": None,
            "Time Reporter Status": None,
            "Time Reporter Type": None,
            "Workgroup": None,
            "Taskgroup": None,
            "Time Zone": None,
        }
        column_fill_8 = {
            "Empl ID": None,
            "CONTRACT_NUM": None,
            "Contract Number": None,
            "Contract Begin Date": None,
            "Contract End Date": None,
            "Signature Date": None,
            "Contract Status": None,
            "Contract Template ID": None,
            "Contract Expected End Date": None,
            "Regulatory Region": None,
            "Effective Date": None,
            "Contract Type": None,
        }
        column_fill_8_1 = {
            "Empl ID": None,
            "Contact Name": None,
            "Same Address as Employee": None,
            "Primary Contact": None,
            "Telephone": None,
            "Relationship to Employee": None,
            #"Same Phone as Employee": None,
            "Address Type": None,
            "Phone Type": None,
        }
        column_fill_9 = {
            "Empl ID": None,
            "Profile Type": None,
            "Content Type": None,
            "Education Level": None,
            "Major Code": None,
            "Date Acquired": None,
            "Highest Education Level": None,
            "Graduate Status": None,
            "School Code": None,
        }
        column_fill_9_1 = {
            "Empl ID": None,
            "Profile Type": None,
            "Content Type": None,
            "Education Level": None,
            "Major Code": None,
            "Date Acquired": None,
            "Highest Education Level": None,
            "Graduate Status": None,
            "School Code": None,
        }
        column_fill_11 = {
            "Empl ID": None,
            "Effective Date": None,
            "Source ID": None,
            "SubSource ID": None,
            "Employee Referral ID": None,
            "Source Type": None,
            "Referral Type": None,
        }
        # Map columns for sheet 4 to handle multiple "Empl ID"
        for col in sheet_thong_tin_4.iter_cols(1, sheet_thong_tin_4.max_column):
            header = col[0].value

            if header in column_fill_4:
                column_index = col[0].column

                if header == "Empl ID":
                    if not isinstance(column_fill_4["Empl ID"], list):
                       column_fill_4["Empl ID"] = []
                    column_fill_4["Empl ID"].append(column_index)
                else:
                    column_fill_4[header] = column_index
        print("sheet_thong_tin_4")
        for col in sheet_thong_tin_0.iter_cols(1, sheet_thong_tin_0.max_column):
            header = col[0].value
            if header in column_fill_0:
                column_index = col[0].column
                if header == "Effective Date" or header == "Country":
                    if not isinstance(column_fill_0[header], list):
                        column_fill_0[header] = []
                    column_fill_0[header].append(column_index)
                else:
                    column_fill_0[header] = column_index
        print("sheet_thong_tin_0")
        for col in sheet_thong_tin_1.iter_cols(1, sheet_thong_tin_1.max_column):
            header = col[0].value
            if header in column_fill_1:
                column_index = col[0].column

                if header == "Effective Date":
                    if not isinstance(column_fill_1["Effective Date"], list):
                        column_fill_1["Effective Date"] = []
                    column_fill_1["Effective Date"].append(column_index)
                else:
                    column_fill_1[header] = column_index
        print("sheet_thong_tin_1")
        for col in sheet_thong_tin_2.iter_cols(1, sheet_thong_tin_2.max_column):
            header = col[0].value
            if header in column_fill_2:
                column_index = col[0].column

                if header == "Effective Date":
                    if not isinstance(column_fill_2["Effective Date"], list):
                        column_fill_2["Effective Date"] = []
                    column_fill_2["Effective Date"].append(column_index)
                else:
                    column_fill_2[header] = column_index
        print("sheet_thong_tin_2")
        column_thong_tin = map_columns(sheet_thong_tin, column_thong_tin)
        # column_fill_0 = map_columns(sheet_thong_tin_0, column_fill_0)
        # column_fill_1 = map_columns(sheet_thong_tin_1, column_fill_1)
        # column_fill_2 = map_columns(sheet_thong_tin_2, column_fill_2)
        column_fill_3 = map_columns(sheet_thong_tin_3, column_fill_3)
        # column_fill_4 has already been mapped manually above.
        column_fill_5 = map_columns(sheet_thong_tin_5, column_fill_5)
        column_fill_8 = map_columns(sheet_thong_tin_8, column_fill_8)
        column_fill_8_1 = map_columns(sheet_thong_tin_8_1, column_fill_8_1)
        column_fill_9 = map_columns(sheet_thong_tin_9, column_fill_9)
        column_fill_9_1 = map_columns(sheet_thong_tin_9_1, column_fill_9_1)
        column_fill_11 = map_columns(sheet_thong_tin_11, column_fill_11)
        # Ensure all columns were found
        if (
            None in column_thong_tin.values()
            or None in column_fill_0.values()
            or None in column_fill_1.values()
            or None in column_fill_2.values()
            or None in column_fill_3.values()
            or None in column_fill_4.values()
            or None in column_fill_5.values()
            or None in column_fill_8.values()
            or None in column_fill_8_1.values()
            or None in column_fill_9.values()
            or None in column_fill_9_1.values()
            or None in column_fill_11.values()
        ):
            print("Khong tim thay cot")
        else:
            info_emplid = {}
            for idx, row in enumerate(sheet_thong_tin.iter_rows(min_row=2), start=2):
                ma_nv = row[column_thong_tin["Mã nhân viên"] - 1].value
                job_type = row[
                    column_thong_tin["Danh mục giao nhận công nhân"] - 1
                ].value
                
                if ma_nv:
                    row_index = row[0].row if row[0] is not None else None
                    if row_index is None:
                        continue
                    full_name = row[column_thong_tin["Họ tên"] - 1].value.strip()

                    # Tách họ tên an toàn
                    parts = full_name.split()

                    if len(parts) == 1:
                        # Trường hợp tên chỉ có 1 chữ
                        last_name = parts[0]
                        first_name = ""          # hoặc None tùy yêu cầu hệ thống của bạn
                    else:
                        last_name = parts[0]
                        first_name = " ".join(parts[1:])

                    data_0 = {
                        "Empl ID": ma_nv,
                        "Date of Birth": row[column_thong_tin["Ngày sinh"] - 1].value,
                        "Birth Location": row[column_thong_tin["Địa chỉ thường trú"] - 1].value.rsplit(",", 1)[-1],
                        "Effective Date": row[column_thong_tin["Thời gian thử việc"] - 1].value,
                        "Last Name": last_name,
                        "First Name": first_name,
                        "AC Name": unidecode.unidecode(full_name),
                        "Marital Status": "M",
                        "Gender": Gener(row[column_thong_tin["Giới tính"] - 1].value),
                        "Highest Education Level": "F",
                        "Birth Country": "VNM",
                        "Employee": "Y",
                        "Type of Name": "PRI",
                        "Format Using": "VIE",
                        "Country": "VNM",
                        "National ID Type": "NEWIC",
                        "Address Type": "HOME",
                        "Status as of Effective Date": "A",
                        "Phone Type": "CELL",
                        "Email Type": "BUSN",
                        "Email Address": "N/A@wistron.com",
                        "Regulatory Region": "VNM",
                        "Ethnic Group": "GIN",
                        "Address Line 1": row[column_thong_tin["Địa chỉ thường trú"] - 1].value,
                        "NID as Stored": row[column_thong_tin["Số CCCD/CMND"] - 1].value,
                        "Telephone": row[column_thong_tin["Số điện thoại"] - 1].value,
                    }
                    
                    data_1 = {}
                    data_2 = {}
                    if job_type == "社会工":
                        data_1 = {
                            "Empl ID": ma_nv,
                            "Empl Record": 0,
                            "Organizational Relationship": "EMP",
                            "Probation Date": None,
                            "Position Phone": None,
                            "Probation Status": None,
                            "Effective Date": format_date(
                                row[column_thong_tin["Thời gian thử việc"] - 1].value
                            ),
                            "Effective Sequence": None,
                            "Department": row[column_thong_tin["Bộ phận"] - 1].value,
                            "Job Code": jobcod_1(
                                row[column_thong_tin["Bộ phận"] - 1].value
                            ),
                            "Supervisor ID": None,
                            "Action": "HIR",
                            "Reason Code": "H01",
                            "Location Code": "A15",
                            "Company": None,
                            "Holiday Schedule": "WVN",
                            "Employee Classification": "A",
                            "Salary Administration Plan": "GBD",
                            "Salary Grade": "W1",
                            "Business Unit": "WT",
                            "Regulatory Region": "VNM",
                            "Pay Group": "WVNEMP",
                            "Job Indicator": "P",
                            "Establishment ID": None,
                            "Supervisor Level": None,
                            "Labor Type": 11,
                            "Effective Date": format_date(
                                row[column_thong_tin["Thời gian thử việc"] - 1].value
                            ),
                            "Benefit Program": "VNM",
                        }
                    if job_type == "派遣工":
                        data_2 = {
                            "Empl ID": ma_nv,
                            "Empl Record": 0,
                            "Organizational Relationship": "CWR",
                            "Probation Date": None,
                            "Position Phone": None,
                            "Probation Status": None,
                            "Effective Date": format_date(
                                row[column_thong_tin["Thời gian thử việc"] - 1].value
                            ),
                            "Effective Sequence": None,
                            "Department": row[column_thong_tin["Bộ phận"] - 1].value,
                            "Job Code": jobcode_2(
                                row[column_thong_tin["Bộ phận"] - 1].value
                            ),
                            "Supervisor ID": None,
                            "Action": "ADD",
                            "Reason Code": "DIP",
                            "Location Code": "A15",
                            "Company": None,
                            "Holiday Schedule": "WVN",
                            "Employee Classification": "D",
                            "Salary Administration Plan": "GBD",
                            "Salary Grade": "00",
                            "Business Unit": "WT",
                            "Regulatory Region": "VNM",
                            "Pay Group": "WVNCWR",
                            "Job Indicator": "P",
                            "Establishment ID": None,
                            "Labor Type": 11,
                            "Effective Date": format_date(
                                row[column_thong_tin["Thời gian thử việc"] - 1].value
                            ),
                            "Benefit Program": "VNM",
                        }
                    data_3 = {
                        "Empl ID": ma_nv,
                        "Empl Record": 0,
                        "Effective Date": row[
                            column_thong_tin["Thời gian thử việc"] - 1
                        ].value,
                        "Schedule Group": "DSVNM",
                        "Schedule ID": "08001700_MS_1H",
                    }
                    data_4 = {
                        "Empl ID": ma_nv,
                        "Empl Record": 0,
                        "Badge Type": "TC0",
                        "Empl ID": ma_nv,
                        "Effective Date": row[
                            column_thong_tin["Thời gian thử việc"] - 1
                        ].value,
                        "Effective Sequence": 0,
                        "Status as of Effective Date": "A",
                        "Badge Number": row[column_thong_tin["Số thẻ"] - 1].value,
                    }
                    data_5 = {
                        "Empl ID": ma_nv,
                        "Empl Record": 0,
                        "Effective Date": row[
                            column_thong_tin["Thời gian thử việc"] - 1
                        ].value,
                        "Time Reporter Status": "A",
                        "Time Reporter Type": "P",
                        "Workgroup": "WISTN",
                        "Taskgroup": "PSNONTASK",
                        "Time Zone": "CHN",
                    }
                    data_8 = {}
                    if job_type == "社会工":
                        data_8 = {
                            "Empl ID": ma_nv,
                            "CONTRACT_NUM": 0,
                            "Contract Number": 0,
                            "Contract Begin Date": row[
                                column_thong_tin["Thời gian thử việc"] - 1
                            ].value,
                            "Contract End Date": row[
                                column_thong_tin["Ngày kết thúc hợp đồng"] - 1
                            ].value,
                            "Signature Date": row[
                                column_thong_tin["Thời gian thử việc"] - 1
                            ].value,
                            "Contract Status": "A",
                            "Contract Template ID": None,
                            "Contract Expected End Date": row[
                                column_thong_tin["Ngày kết thúc hợp đồng"] - 1
                            ].value,
                            "Regulatory Region": "VNM",
                            "Effective Date": row[
                                column_thong_tin["Thời gian thử việc"] - 1
                            ].value,
                            "Contract Type": "CDI",
                        }
                    data_8_1 = {
                        "Empl ID": ma_nv,
                        "Contact Name": row[
                            column_thong_tin["Người liên hệ khẩn cấp"] - 1
                        ].value,
                        "Same Address as Employee": None,
                        "Primary Contact": "Y",
                        "Telephone": row[
                            column_thong_tin["Số điện thoại liên hệ khẩn cấp"] - 1
                        ].value,
                        "Relationship to Employee": relationship(
                            row[
                                column_thong_tin[
                                    "Mối quan hệ với người liên lạc khẩn cấp"
                                ]
                                - 1
                            ].value
                        ),
                        #"Same Phone as Employee": None,
                        "Address Type": None,
                        "Phone Type": "CELL",
                    }
                    data_9 = {
                        "Empl ID": ma_nv,
                        "Profile Type": "PERSON",
                        "Content Type": "DEG",
                        "Education Level": None,
                        "Major Code": None,
                        "Date Acquired": None,
                        "Highest Education Level": None,
                        "Graduate Status": None,
                        "School Code": None,
                    }
                    data_9_1 = {
                        "Empl ID": ma_nv,
                        "Profile Type": "PERSON",
                        "Content Type": "DEG",
                        "Education Level": "F",
                        "Major Code": "CN101",
                        "Date Acquired": row[
                            column_thong_tin["Thời gian thử việc"] - 1
                        ].value,
                        "Highest Education Level": "Y",
                        "Graduate Status": "G",
                        "School Code": "VNH0001",
                    }
                    data_11 = {
                        "Empl ID": ma_nv,
                        "Effective Date": row[
                            column_thong_tin["Thời gian thử việc"] - 1
                        ].value,
                        "Source ID": "1018",
                        "SubSource ID": SubSource(
                            row[column_thong_tin["Nhà cung cấp"] - 1].value
                        ),
                        "Employee Referral ID": row[
                            column_thong_tin["Người giới thiệu"] - 1
                        ].value,
                        "Source Type": None,
                        "Referral Type": None,
                    }
                    # data_columns = ["Effective Date"]
                    info_emplid[ma_nv] = {"Mã Nhân viên": ma_nv}
                    print(info_emplid[ma_nv] )
                    fill_columns(sheet_thong_tin_0, row_index, column_fill_0, data_0)
                    
                    if data_1 != {}:
                        fill_columns(
                            sheet_thong_tin_1, row_index, column_fill_1, data_1
                        )
                        remove_empty_rows(sheet_thong_tin_1)
                    if data_2 != {}:
                        fill_columns(
                            sheet_thong_tin_2, row_index, column_fill_2, data_2
                        )
                        remove_empty_rows(sheet_thong_tin_2)

                    fill_columns(sheet_thong_tin_3, row_index, column_fill_3, data_3)
                    fill_columns(sheet_thong_tin_4, row_index, column_fill_4, data_4)
                    fill_columns(sheet_thong_tin_5, row_index, column_fill_5, data_5)
                    if data_8 != {}:
                        fill_columns(
                            sheet_thong_tin_8, row_index, column_fill_8, data_8
                        )
                        remove_empty_rows(sheet_thong_tin_8)
                    fill_columns(
                        sheet_thong_tin_8_1, row_index, column_fill_8_1, data_8_1
                    )
                    fill_columns(sheet_thong_tin_9, row_index, column_fill_9, data_9)
                    fill_columns(
                        sheet_thong_tin_9_1, row_index, column_fill_9_1, data_9_1
                    )
                    fill_columns(sheet_thong_tin_11, row_index, column_fill_11, data_11)
                
        # Save workbooks after modification
        file_0.save(f"{path}\\Logs\\0_PersonData_copy.xlsx")
        file_1.save(f"{path}\\Logs\\1_JobDataEMP_copy.xlsx")
        file_2.save(f"{path}\\Logs\\2_JobDataCWR_copy.xlsx")
        file_3.save(f"{path}\\Logs\\3_WorkSchedule_copy.xlsx")
        file_4.save(f"{path}\\Logs\\4_Badge_copy.xlsx")
        file_5.save(f"{path}\\Logs\\5_CreateTimeReporter_copy.xlsx")
        file_8.save(f"{path}\\Logs\\8_ContractData_copy.xlsx")
        file_8_1.save(f"{path}\\Logs\\8_EmergencyContact_copy.xlsx")
        file_9.save(f"{path}\\Logs\\9_Education 01_copy.xlsx")
        file_9_1.save(f"{path}\\Logs\\9_Education 02_copy.xlsx")
        file_11.save(f"{path}\\Logs\\11_PersApplicantInfo_copy.xlsx")
        return "Fill Success"
    except Exception as e:
        print("Error", e)
        return "Error"
    
