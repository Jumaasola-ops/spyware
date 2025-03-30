def analyze_threat():
    """Shows how to detect the simulated malware"""
    print("\n🛡 Malware Detection Analysis")
    print("--------------------------")
    
    indicators = [
        "Requests to localhost:5000",
        "SIM-DEVICE-* device IDs",
        "Sudden SMS/call log access"
    ]
    
    print("🔎 Key Detection Indicators:")
    for i, indicator in enumerate(indicators, 1):
        print(f"{i}. {indicator}")
    
    print("\n💡 Mitigation: Use Android AppGuard or AppScan")

if __name__ == '__main__':
    analyze_threat()