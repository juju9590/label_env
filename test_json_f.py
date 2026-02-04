import json
import os

label_map = {"Normal": 1, "WrongWay": 2}

with open('test_label.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"--- 진단 시작: 읽어온 데이터 개수 = {len(data)}개 ---")

for index, item in enumerate(data):
    print(f"[{index+1}번 사진 처리 시도]")
    
    # 파일명 추출 확인
    image_path = item['data']['image']
    full_name = os.path.basename(image_path)
    file_name_only = os.path.splitext(full_name)[0]
    label_file_name = f"{file_name_only}.txt"
    print(f"   생성할 파일명: {label_file_name}")

    # 라벨 데이터 존재 확인
    results = item['annotations'][0].get('result', [])
    print(f"   찾은 물체 개수: {len(results)}개")

    if len(results) > 0:
        with open(label_file_name, 'w') as f_out:
            for result in results:
                box = result['value']
                label_name = box['rectanglelabels'][0]
                
                x_center = (box['x'] + box['width'] / 2) / 100
                y_center = (box['y'] + box['height'] / 2) / 100
                w = box['width'] / 100
                h = box['height'] / 100
                
                class_id = label_map.get(label_name, 1) 
                f_out.write(f"{class_id} {x_center:.6f} {y_center:.6f} {w:.6f} {h:.6f}\n")
        print(f"   ✅ {label_file_name} 저장 완료!")
    else:
        print("   ⚠️ 라벨링 데이터가 없어서 파일을 만들지 않았습니다.")

print("--- 진단 종료 ---")