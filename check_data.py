import json
import os

# 1. 설정 및 카운터 준비
label_map = {"Normal": 1, "WrongWay": 2}
stats = {"Normal": 0, "WrongWay": 0}

with open('test_label.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"--- 🚀 총 {len(data)}장의 이미지 처리를 시작합니다 ---")

for item in data:
    # A. 파일 이름 준비
    image_path = item['data']['image']
    file_name = os.path.basename(image_path).replace('.jpg', '.txt')
    
    # B. 라벨 정보 가져오기
    results = item['annotations'][0].get('result', [])
    
    # C. 파일 쓰기 및 통계 계산
    with open(file_name, 'w') as f_out:
        for result in results:
            label_name = result['value']['rectanglelabels'][0]
            
            # 통계 업데이트 📈
            if label_name in stats:
                stats[label_name] += 1
            
            # YOLO 좌표 계산 (이전과 동일)
            # ... (생략) ...
            # f_out.write(...)

print("\n--- 📊 최종 라벨 통계 ---")
print(f"정상 주행(Normal): {stats['Normal']}개")
print(f"역주행(WrongWay): {stats['WrongWay']}개")