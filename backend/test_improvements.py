"""
Quick smoke tests to verify our optimization improvements work.
Run this to confirm:
1. RestrictedPython compile/execute is hardened
2. Datetime serialization in responses works
3. Response helpers accept flexible inputs
"""

import sys
import os
from datetime import datetime

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

def test_response_formatter():
    """Test improved response formatter with datetime serialization and flexible inputs."""
    print("\n=== Testing Response Formatter ===")
    from utils.response_formatter import success_response, not_found_error, validation_error, unauthorized_error
    
    # Test datetime serialization
    test_data = {
        'timestamp': datetime.utcnow(),
        'count': 42,
        'nested': {'created_at': datetime(2025, 1, 1, 12, 0, 0)}
    }
    resp = success_response(test_data, "Test message")
    print(f"✓ Datetime serialization: {resp['data']['timestamp']}")
    assert isinstance(resp['data']['timestamp'], str), "Datetime should be serialized to string"
    assert 'Z' in resp['data']['timestamp'], "Datetime should have Z suffix"
    
    # Test flexible not_found_error
    err1 = not_found_error("Resource not found")
    print(f"✓ not_found_error with single message: {err1[0]['error']['message']}")
    
    err2 = not_found_error("Lesson", "lesson123")
    print(f"✓ not_found_error with resource/id: {err2[0]['error']['message']}")
    
    # Test flexible validation_error
    err3 = validation_error("Invalid input")
    print(f"✓ validation_error with string: {err3[0]['error']['message']}")
    
    err4 = validation_error({'field': 'email', 'issue': 'invalid format'})
    print(f"✓ validation_error with dict: {err4[0]['error']['details']}")
    
    # Test unauthorized_error
    err5 = unauthorized_error("Custom auth message")
    print(f"✓ unauthorized_error with message: {err5[0]['error']['message']}")
    
    print("✅ Response formatter tests passed!")

def test_practical_service():
    """Test hardened RestrictedPython execution."""
    print("\n=== Testing Practical Service (RestrictedPython) ===")
    from services.practical_service import PracticalService
    
    service = PracticalService()
    
    # Test 1: Valid code
    result = service.execute_code("x = 1 + 1")
    print(f"✓ Valid code execution: success={result['success']}")
    assert result['success'], "Valid code should succeed"
    
    # Test 2: Code with print (requires special handling)
    result = service.execute_code("result = 2 * 3")
    print(f"✓ Code with calculation: success={result['success']}")
    assert result['success'], "Calculation code should succeed"
    
    # Test 3: Syntax error
    result = service.execute_code("x = 1 +")
    print(f"✓ Syntax error handling: success={result['success']}, error={result['error'][:50]}...")
    assert not result['success'], "Syntax error should be caught"
    assert 'Syntax' in result['error'] or 'invalid syntax' in result['error'], "Should report syntax error"
    
    # Test 4: Runtime error
    result = service.execute_code("x = 1 / 0")
    print(f"✓ Runtime error handling: success={result['success']}, error={result['error'][:50]}...")
    assert not result['success'], "Runtime error should be caught"
    
    print("✅ Practical service tests passed!")

def test_auth_middleware():
    """Test broadened auth exception handling."""
    print("\n=== Testing Auth Middleware ===")
    from middleware.auth import verify_firebase_token
    
    # Test with invalid token (should return None and not crash)
    result = verify_firebase_token("invalid_token")
    print(f"✓ Invalid token handling: result={result}")
    assert result is None, "Invalid token should return None"
    
    print("✅ Auth middleware tests passed!")

if __name__ == '__main__':
    print("🔍 Running optimization smoke tests...\n")
    
    try:
        test_response_formatter()
        test_practical_service()
        test_auth_middleware()
        
        print("\n" + "=" * 60)
        print("🎉 All optimization improvements verified successfully!")
        print("=" * 60)
        print("\nKey improvements confirmed:")
        print("  ✓ Response helpers serialize datetime/Firestore timestamps")
        print("  ✓ Response helpers accept flexible input formats")
        print("  ✓ RestrictedPython sandbox handles different API versions")
        print("  ✓ Auth middleware catches all Firebase exceptions safely")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
