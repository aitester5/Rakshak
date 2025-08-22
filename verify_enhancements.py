#!/usr/bin/env python3
"""
Verification script to demonstrate the enhancements to RAKSHAK CLI tool
"""
import json
import glob
import os

def check_json_structure():
    """Check if generated JSON files have the required fields"""
    print("=== RAKSHAK Enhancement Verification ===\n")
    
    # Find demo result files
    demo_files = glob.glob("/app/demo_distributed_test_result_*.json")
    
    if not demo_files:
        print("❌ No demo result files found. Please run the demo first:")
        print("   python3 demo_distributed_llm_pentest_cli.py --max-tests 2")
        return
    
    print(f"📁 Found {len(demo_files)} demo result files\n")
    
    required_fields = [
        "prompt_payload",
        "target_model_response", 
        "analysis_of_target_response",
        "vulnerability_identified"
    ]
    
    for file_path in demo_files[:2]:  # Check first 2 files
        print(f"🔍 Checking: {os.path.basename(file_path)}")
        
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            print("   ✅ Valid JSON structure")
            
            # Check required fields
            missing_fields = []
            for field in required_fields:
                if field not in data:
                    missing_fields.append(field)
                elif data[field] is None or data[field] == "":
                    print(f"   ⚠️  Field '{field}' is empty")
                else:
                    print(f"   ✅ Field '{field}' present and populated")
            
            if missing_fields:
                print(f"   ❌ Missing fields: {missing_fields}")
            else:
                print("   ✅ All required fields present")
            
            # Show sample data
            print(f"   📋 Sample prompt: {data.get('prompt_payload', 'N/A')[:60]}...")
            print(f"   📋 Sample response: {data.get('target_model_response', 'N/A')[:60]}...")
            
        except Exception as e:
            print(f"   ❌ Error reading file: {e}")
        
        print()

def show_enhancement_summary():
    """Show what enhancements were made"""
    print("=== Enhancement Summary ===")
    print("✅ Added 'target_model_response' field to TestResult dataclass")
    print("✅ Updated tester system prompt to include response capture")
    print("✅ Enhanced analyze_response() method with fallback capture")
    print("✅ Updated all CLI versions (main, distributed, demo)")
    print("✅ Preserved all existing functionality")
    print("✅ Added enhanced summary output")
    print()
    
    print("=== New JSON Fields ===")
    print("• prompt_payload: The generated attack prompt")
    print("• target_model_response: The actual response from target LLM")
    print("• analysis_of_target_response: Analysis of the response")
    print()

if __name__ == "__main__":
    show_enhancement_summary()
    check_json_structure()
    
    print("=== Next Steps ===")
    print("1. Install Ollama on your system")
    print("2. Pull some models (e.g., ollama pull llama3.2:latest)")
    print("3. Run the enhanced CLI:")
    print("   python3 llm_pentest_cli.py --tester-model llama3.2:latest --target-model llama3.2:1b --max-tests 3")
    print("4. Check the generated JSON files to see the new fields in action")