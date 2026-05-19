
# Quy trình đánh giá hiệu xuất cuối năm
# KPI tối đa 5 điểm

# Nhập ID
while True :
  employess_id = input('Nhập ID nhân viên: ')
  while not employess_id.strip() :
    employess_id = input('ID nhân viên không được để trống !! Vui lòng nhập lại: ')

  # Nhập tên
  full_name = input('Nhập họ và tên: ')
  while not full_name.strip() :
    full_name = input('Họ và tên nhân viên không được để trống !! Vui lòng nhập lại: ')

  # Lương
  while True :  
    current_salary = input('Nhập lương: ')
    
    if not current_salary.strip():
      current_salary = float(input('Lương không được để trống !! Vui lòng nhập lại'))
      continue
    
    try: 
      current_salary = float(current_salary)
    except ValueError :
      print('Vui lòng nhập số')
      continue
    
    if current_salary <= 0 :
      print('Lương phải lớn hơn 0 . Vui lòng nhập lại')
      continue
    
    break

  # KPI
  while True :
    performance = input('Nhập KPI: ')
    
    if not performance.strip():
      performance = float(input('KPI không được để trống !! Vui lòng nhập lại'))
      continue
    
    try: 
      performance = float(performance)
    except ValueError :
      print('Vui lòng nhập số')
      continue
    
    if performance <= 0 or performance > 5 :
      print('KPI không đc <0 or >5 . Vui lòng nhập lại')
      continue
    
    break
    
  # số năm kinh nghiệm
  while True :
    year_of_experience = input('Nhập số năm kinh nghiệm')
    
    if not year_of_experience.strip() :
      print('Không được bỏ trống . Vui lòng nhập lại')
      continue
    
    try :
      year_of_experience = int(year_of_experience) 
    except ValueError :
      print('Kiểu dữ liệu không hợp lệ . Phải nhập số nguyên')
      continue
    
    if year_of_experience <0 :
      print('Số năm kinh nghiệm phải > 0')
      continue 
    
    break

  # In thông tin nhân viên
  print('='*40)
  print('        E-PROFILE CẬP NHẬT        ')
  print('='*40)
  print(f'{'ID': < 15} {employess_id}')
  print(f'{'Name': < 15} {full_name}')
  print(f'{'Salary': < 15} {current_salary} VNĐ')
  print(f'{'KPI Score': < 15} {performance}')
  print(f'{'Experience': < 15} {year_of_experience} years')
  print('='*40)
  print('        IT SYSTEM LOG        ')
  print('='*40)
  print(f'{'employess_id' : <15}| {type(employess_id)}')
  print(f'{'employess_name' : <15}| {type(full_name)}')
  print(f'{'current_salary' : <15}| {type(current_salary)}')
  print(f'{'performance_score' : <15}| {type(performance)}')
  print(f'{'experience_years' : <15}| {type(year_of_experience)}')

  check = input('Bạn có muốn tiếp tục thêm nhân viên không (y/n): ').strip().lower()
  if check == 'y':
    continue
  else :
    print('Đang tắt Kiosk... Tạm biệt!')
    break
