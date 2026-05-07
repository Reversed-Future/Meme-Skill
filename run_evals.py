import os
import json
import sys
from meme_skill import MemeSkill

def load_evals(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def evaluate_assertion(result, assertion):
    actual_path = assertion['actual_path']
    expected = assertion['expected']
    
    if actual_path in result:
        actual = result[actual_path]
    else:
        return False, f"路径 '{actual_path}' 不存在于结果中"
    
    assertion_type = assertion['type']
    
    if assertion_type == 'boolean':
        return actual == expected, f"实际值: {actual}, 期望值: {expected}"
    
    elif assertion_type == 'contains':
        if actual is None:
            return False, f"实际值为 None"
        return expected in str(actual), f"实际值: {actual}, 应包含: {expected}"
    
    elif assertion_type == 'contains_any':
        if actual is None:
            return False, f"实际值为 None"
        actual_str = str(actual)
        for item in expected:
            if item in actual_str:
                return True, f"实际值: {actual}, 包含: {item}"
        return False, f"实际值: {actual}, 应包含其中之一: {expected}"
    
    elif assertion_type == 'equals':
        return actual == expected, f"实际值: {actual}, 期望值: {expected}"
    
    elif assertion_type == 'greater_than':
        if actual is None:
            return False, f"实际值为 None"
        return actual > expected, f"实际值: {actual}, 应大于: {expected}"
    
    elif assertion_type == 'is_dict':
        return isinstance(actual, dict), f"实际类型: {type(actual).__name__}, 应为 dict"
    
    else:
        return False, f"未知断言类型: {assertion_type}"

def run_eval(eval_case, meme_skill):
    prompt = eval_case['prompt']
    assertions = eval_case.get('assertions', [])
    
    print("\n" + "="*60)
    print(f"测试用例 #{eval_case['id']}: {prompt}")
    print(f"期望输出: {eval_case['expected_output']}")
    
    results = []
    
    if '设置表情包目录' in prompt:
        directory = os.path.join(os.path.dirname(__file__), 'test_memes')
        success, message = meme_skill.set_meme_directory(directory)
        result = {'success': success, 'message': message}
        print(f"执行结果: {message}")
    
    elif '查看表情包信息' in prompt:
        info = meme_skill.get_meme_info()
        result = info
        if isinstance(info, dict):
            print(f"目录: {info.get('directory')}")
            print(f"表情包数量: {info.get('total_memes')}")
            print(f"关键词数量: {info.get('keyword_count')}")
        else:
            print(f"结果: {info}")
    
    else:
        result = meme_skill.process_message(prompt)
        print(f"should_send_meme: {result.get('should_send_meme')}")
        print(f"meme_path: {result.get('meme_path')}")
        print(f"confidence: {result.get('confidence')}")
    
    passed_count = 0
    total_count = len(assertions)
    
    for assertion in assertions:
        passed, evidence = evaluate_assertion(result, assertion)
        results.append({
            'name': assertion['name'],
            'text': assertion['text'],
            'passed': passed,
            'evidence': evidence
        })
        status = '通过' if passed else '失败'
        print(f"  [{status}] {assertion['text']}")
        if not passed:
            print(f"     证据: {evidence}")
        if passed:
            passed_count += 1
    
    return {
        'eval_id': eval_case['id'],
        'prompt': prompt,
        'result': result,
        'assertions': results,
        'passed_count': passed_count,
        'total_count': total_count,
        'pass_rate': passed_count / total_count if total_count > 0 else 0
    }

def main():
    evals_path = os.path.join(os.path.dirname(__file__), 'evals', 'evals.json')
    
    if not os.path.exists(evals_path):
        print(f"错误: 评估文件不存在: {evals_path}")
        sys.exit(1)
    
    evals_data = load_evals(evals_path)
    meme_skill = MemeSkill()
    
    test_memes_dir = os.path.join(os.path.dirname(__file__), 'test_memes')
    meme_skill.set_meme_directory(test_memes_dir)
    
    print(f"开始运行技能测试: {evals_data['skill_name']}")
    print(f"测试用例数量: {len(evals_data['evals'])}")
    print(f"使用测试目录: {test_memes_dir}")
    
    all_results = []
    overall_passed = 0
    overall_total = 0
    
    for eval_case in evals_data['evals']:
        result = run_eval(eval_case, meme_skill)
        all_results.append(result)
        overall_passed += result['passed_count']
        overall_total += result['total_count']
    
    print("\n" + "="*60)
    print("测试汇总")
    print("="*60)
    print(f"总断言数: {overall_total}")
    print(f"通过断言数: {overall_passed}")
    print(f"通过率: {overall_passed / overall_total * 100:.2f}%")
    
    for result in all_results:
        status = 'OK' if result['pass_rate'] == 1.0 else 'FAIL'
        print(f"  [{status}] 测试 #{result['eval_id']}: {result['passed_count']}/{result['total_count']} 通过")
    
    output_dir = os.path.join(os.path.dirname(__file__), 'evals', 'results')
    os.makedirs(output_dir, exist_ok=True)
    
    with open(os.path.join(output_dir, 'results.json'), 'w', encoding='utf-8') as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)
    
    print(f"\n测试结果已保存到: {output_dir}/results.json")
    
    return overall_passed == overall_total

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)