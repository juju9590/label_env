import json

# 1. 파일 읽기
with open('test_label.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 2. 첫 번째 데이터의 'id'와 'annotations' 개수 확인
first_item = data[0]
print(f"이미지 ID: {first_item.get('id')}")
print(f"라벨링된 물체 개수: {len(first_item.get('annotations', [0])[0].get('result', []))}")


# 첫 번째 물체의 결과(result) 가져오기
results = data[0]['annotations'][0]['result']
first_box = results[0]['value']

# 1. 라벨 스튜디오 값 (퍼센트 단위)
ls_x = first_box['x']
ls_w = first_box['width']

# 2. YOLO용 중앙점 X 계산 (0~1 사이 값)
# 공식: (왼쪽끝 + 너비의 절반) / 100
yolo_x_center = (ls_x + ls_w / 2) / 100

print(f"원본 X: {ls_x}, 원본 Width: {ls_w}")
print(f"변환된 YOLO X Center: {yolo_x_center}")

# 3개의 물체를 하나씩 꺼내서 반복 처리
for i, result in enumerate(results):
    box = result['value']
    label = box['rectanglelabels'][0]
    
    # YOLO 좌표 계산
    x_center = (box['x'] + box['width'] / 2) / 100
    y_center = (box['y'] + box['height'] / 2) / 100
    w = box['width'] / 100
    h = box['height'] / 100
    
    # 클래스 번호 지정 (Normal=0, WrongWay=1 로 가정)
    class_id = 0 if label == "Normal" else 1
    
    print(f"물체 {i+1} [{label}]: {class_id} {x_center:.4f} {y_center:.4f} {w:.4f} {h:.4f}")

    # 저장할 파일 이름 설정 (이미지 이름과 맞춰야 함)
label_file_path = "car_sample_01.txt"

with open(label_file_path, 'w') as f:
    for i, result in enumerate(results):
        # ... (아까 작성한 좌표 변환 코드) ...
        
        # 파일에 한 줄씩 기록: class x_center y_center w h
        line = f"{class_id} {x_center:.6f} {y_center:.6f} {w:.6f} {h:.6f}\n"
        f.write(line)

print(f"저장 완료: {label_file_path}")

# data는 여러 장의 사진 정보가 들어있는 리스트입니다.
for item in data:
    image_id = item['id']
    # 각 이미지 안에 들어있는 라벨링 결과(annotations)를 처리합니다.
    annotations = item['annotations']
    
    # 여기서 아까 만든 파일 저장 로직을 실행하면 되겠죠?
    # 파일 이름도 각 이미지의 ID나 파일명에 맞춰서 생성할 수 있습니다.
    file_name = f"image_{image_id}.txt"
    print(f"현재 처리 중인 파일: {file_name}")


    for item in data:
    # item 안에 어떤 '방'들이 있는지 확인해봅시다
        print(f"현재 아이템의 키 목록: {item.keys()}")
    
    # 만약 'data'라는 키가 있다면 그 안에는 무엇이 들어있을까요?
    if 'data' in item:
        print(f"data 키 내부: {item['data']}")

import os

image_path = item['data']['image'] # '/data/upload/1/20f0b6cd-wy_51.jpg'
# 1. 경로에서 파일명만 추출
full_name = os.path.basename(image_path) # '20f0b6cd-wy_51.jpg'

# 2. 확장자를 .txt로 바꾸기
file_name_only = os.path.splitext(full_name)[0] # '20f0b6cd-wy_51'
label_file_name = f"{file_name_only}.txt" # '20f0b6cd-wy_51.txt'

print(f"생성될 라벨 파일명: {label_file_name}")