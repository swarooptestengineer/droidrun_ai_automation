import asyncio
import os
from llama_index.llms.google_genai import GoogleGenAI
from droidrun import DroidAgent, AdbTools
import time


async def run_test(test_name, goal, llm, tools):
    """Run a single test with Google Gemini"""
    print(f"\n🧪 Test: {test_name}")
    print(f"Goal: {goal}")
    print("-" * 50)

    try:
        agent = DroidAgent(
            goal=goal,
            llm=llm,
            tools=tools,
            vision=True,
            reasoning=True,
            timeout=180  # Increased timeout for navigation
        )

        result = await agent.run()
        status = "✅ PASSED" if result['success'] else "❌ FAILED"
        print(f"Result: {status}")

        if result.get('output'):
            print(f"Output: {result['output']}")
        if result.get('error'):
            print(f"Error: {result['error']}")

        return result['success']

    except Exception as e:
        error_msg = str(e)
        print(f"❌ FAILED - Exception: {error_msg}")

        # Handle quota exceeded
        if "429" in error_msg or "quota" in error_msg.lower():
            print("⚠️ QUOTA EXCEEDED: You've used your daily 250 free requests")
            print("💡 Solutions:")
            print("   1. Wait until tomorrow for quota reset")
            print("   2. Use different Google account")
            print("   3. Upgrade to paid plan")

        return False


def verify_google_setup():
    """Verify Google API key setup"""
    api_key = os.getenv('GOOGLE_GENAI_API_KEY')

    if not api_key:
        print("❌ No GOOGLE_GENAI_API_KEY found")
        print("🔧 Get API key from: https://aistudio.google.com/")
        return False

    if not api_key.startswith('AIza'):
        print("❌ Google API key should start with 'AIza'")
        return False

    print(f"✅ Google API key found: {api_key[:20]}...")
    return True


async def test_google_api(llm):
    """Test Google API connection"""
    try:
        print("🔌 Testing Google Gemini API...")
        response = await llm.acomplete("Say 'Google API working'")
        print(f"✅ API Response: {response.text}")
        return True
    except Exception as e:
        print(f"❌ API Test Failed: {e}")
        return False


async def main():
    try:
        print("🛒 FLIPKART TESTING WITH GOOGLE GEMINI")
        print("=" * 55)

        # Verify API setup
        if not verify_google_setup():
            return

        # Setup Google Gemini
        print("🤖 Initializing Google Gemini...")
        llm = GoogleGenAI(
            api_key=os.getenv('GOOGLE_GENAI_API_KEY'),
            model="gemini-2.5-flash",  # Latest and fastest model
            timeout=60
        )

        # Test API first
        if not await test_google_api(llm):
            return

        # Setup Android device
        print("📱 Connecting to Android device...")
        tools = await AdbTools.create()
        print("✅ Device connected!")

        print("\n🚀 Starting 5 Essential Flipkart Tests...")
        print("⚠️  Using Google's free tier (250 requests/day)")

        # 5 Essential Tests (optimized for quota)
        tests = [
            ("1. App Launch",
             "Open Flipkart app and wait for home screen to load completely"),

            ("2. Search Function",
             "Tap search bar, type 'samasung mobile phone' and verify search results show"),

            ("3. Product Details",
             "From search results, open any product to view details page"),

            ("4. Add to Cart",
             "Add the product to shopping cart and verify cart icon updates"),

            ("5. Navigation Test",
             "Navigate between Home, Categories, and Account sections")
        ]

        passed = 0
        total = len(tests)
        request_count = 0

        for i, (test_name, goal) in enumerate(tests, 1):
            print(f"\n📍 Test {i}/{total} (Request #{request_count + 1})")

            # Add delay to respect rate limits
            if i > 1:
                print("⏳ Waiting 10 seconds to avoid rate limits...")
                await asyncio.sleep(10)

            success = await run_test(test_name, goal, llm, tools)
            request_count += 1

            if success:
                passed += 1
            else:
                # If quota exceeded, stop testing
                if request_count >= 5 and passed == 0:  # Multiple failures might indicate quota issue
                    print("🛑 Multiple failures detected - possibly quota exceeded")
                    break

        # Final Results
        print("\n" + "=" * 55)
        print(f"📊 FINAL RESULTS: {passed}/{total} tests passed")
        print(f"📈 API Requests Used: ~{request_count}")
        print(f"🎯 Success Rate: {(passed / total) * 100:.1f}%")

        if passed == total:
            print("🎉 PERFECT! All Flipkart features working!")
        elif passed >= 3:
            print("✅ GREAT! Core functionality verified")
        elif passed >= 1:
            print("👍 PARTIAL SUCCESS - Some features working")
        else:
            print("❌ ISSUES DETECTED - Check error messages above")

        remaining_quota = max(0, 250 - request_count * 5)  # Rough estimate
        print(f"📊 Estimated remaining daily quota: ~{remaining_quota} requests")

        print("=" * 55)

    except Exception as e:
        print(f"❌ Setup Error: {e}")
        print("\n🔧 GOOGLE SETUP CHECKLIST:")
        print("1. Get API key: https://aistudio.google.com/")
        print("2. Set environment: export GOOGLE_GENAI_API_KEY='AIza...'")
        print("3. Install package: pip install llama-index-llms-google-genai")
        print("4. Connect Android device with USB debugging")
        print("5. Install Flipkart app on device")


if __name__ == "__main__":
    asyncio.run(main())