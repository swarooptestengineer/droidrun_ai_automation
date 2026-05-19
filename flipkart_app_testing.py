import asyncio
import os
from llama_index.llms.google_genai import GoogleGenAI
from droidrun import DroidAgent, AdbTools
from datetime import datetime


class FlipkartTestSuite:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.test_results = []

    async def run_test(self, test_name, goal, timeout=120):
        """Run individual test and track results"""
        print(f"\n🧪 Running: {test_name}")
        print(f"Goal: {goal}")
        print("-" * 50)

        try:
            agent = DroidAgent(
                goal=goal,
                llm=self.llm,
                tools=self.tools,
                vision=True,
                reasoning=True,
                timeout=timeout
            )

            result = await agent.run()

            status = "✅ PASSED" if result['success'] else "❌ FAILED"
            print(f"Result: {status}")

            self.test_results.append({
                'test': test_name,
                'status': 'PASSED' if result['success'] else 'FAILED',
                'output': result.get('output', ''),
                'error': result.get('error', '')
            })

            if result.get('output'):
                print(f"Output: {result['output']}")
            if result.get('error'):
                print(f"Error: {result['error']}")

        except Exception as e:
            print(f"❌ FAILED - Exception: {str(e)}")
            self.test_results.append({
                'test': test_name,
                'status': 'FAILED',
                'error': str(e)
            })

    async def run_complete_test_suite(self):
        """Execute comprehensive Flipkart app testing"""

        print("🛒 FLIPKART COMPREHENSIVE TEST SUITE")
        print("=" * 60)
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()

        # 1. APP LAUNCH & INITIAL SETUP
        await self.run_test(
            "App Launch & Splash Screen",
            "Open Flipkart app, wait for splash screen to load completely, and verify home screen appears"
        )

        await self.run_test(
            "Location Permission",
            "Handle location permission popup if it appears, either allow or deny, and ensure app continues normally"
        )

        await self.run_test(
            "Home Screen Load",
            "Verify Flipkart home screen loads with banners, categories, and product recommendations visible"
        )

        # 2. SEARCH FUNCTIONALITY
        await self.run_test(
            "Basic Search",
            "Use search bar to search for 'iPhone 15' and verify search results appear with relevant products"
        )

        await self.run_test(
            "Search Filters",
            "Search for 'laptop', apply price filter (20000-50000), brand filter, and verify filtered results"
        )

        await self.run_test(
            "Search Suggestions",
            "Type 'sam' in search bar and verify auto-suggestions appear, then select one suggestion"
        )

        # 3. PRODUCT BROWSING
        await self.run_test(
            "Category Browse",
            "Navigate to Electronics category, then to Mobiles subcategory, and browse through product listings"
        )

        await self.run_test(
            "Product Details",
            "Open any product, scroll through product details, view images, check specifications and reviews"
        )

        await self.run_test(
            "Product Images",
            "In product details page, tap on product images to view in full screen and swipe through multiple images"
        )

        await self.run_test(
            "Product Reviews",
            "Scroll to reviews section in product page, read reviews, check ratings, and verify review sorting options"
        )

        # 4. WISHLIST & FAVORITES
        await self.run_test(
            "Add to Wishlist",
            "Find a product and add it to wishlist by clicking the heart icon, verify success message"
        )

        await self.run_test(
            "View Wishlist",
            "Navigate to wishlist section and verify previously added items appear in the list"
        )

        # 5. CART FUNCTIONALITY
        await self.run_test(
            "Add to Cart",
            "Add a product to cart, verify cart icon shows item count, and success message appears"
        )

        await self.run_test(
            "Cart Management",
            "Go to cart, modify quantity of items, remove an item, and verify cart updates correctly"
        )

        await self.run_test(
            "Cart Calculations",
            "In cart page, verify price calculations, discounts, delivery charges, and total amount are correct"
        )

        # 6. USER ACCOUNT (if logged in)
        await self.run_test(
            "Account Section",
            "Navigate to My Account section and verify profile information, orders, addresses sections are accessible"
        )

        await self.run_test(
            "Order History",
            "Check My Orders section and verify past orders are displayed with proper details and status"
        )

        # 7. NAVIGATION & MENU
        await self.run_test(
            "Bottom Navigation",
            "Test all bottom navigation tabs - Home, Categories, Notifications, Account, Cart"
        )

        await self.run_test(
            "Hamburger Menu",
            "Open side navigation menu and test various options like Flipkart Plus, Gift Cards, etc."
        )

        # 8. SPECIAL FEATURES
        await self.run_test(
            "Voice Search",
            "Test voice search functionality if available - tap mic icon and give voice command"
        )

        await self.run_test(
            "Camera Search",
            "Test visual search - use camera to search for products if this feature is available"
        )

        await self.run_test(
            "Flipkart Plus",
            "Check Flipkart Plus section, membership benefits, and related offers"
        )

        # 9. OFFERS & DEALS
        await self.run_test(
            "Daily Deals",
            "Browse through daily deals section and verify deals are properly displayed with countdown timers"
        )

        await self.run_test(
            "Offer Zone",
            "Navigate to offers section and verify various promotional banners and deals are working"
        )

        # 10. APP PERFORMANCE
        await self.run_test(
            "Back Navigation",
            "Navigate deep into app (Home → Category → Product → Reviews) then use back button multiple times"
        )

        await self.run_test(
            "App Refresh",
            "Pull to refresh on home screen and product listings to verify refresh functionality works"
        )

        await self.run_test(
            "Background/Foreground",
            "Minimize app, open another app, then return to Flipkart to verify app state is maintained"
        )

        # 11. ERROR HANDLING
        await self.run_test(
            "Network Error Simulation",
            "Turn off WiFi/mobile data, try to browse products, verify error messages and retry options appear"
        )

        # GENERATE FINAL REPORT
        self.generate_test_report()

    def generate_test_report(self):
        """Generate comprehensive test results report"""
        print("\n" + "=" * 60)
        print("📊 FLIPKART APP TEST RESULTS SUMMARY")
        print("=" * 60)

        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['status'] == 'PASSED')
        failed_tests = total_tests - passed_tests
        pass_rate = (passed_tests / total_tests) * 100 if total_tests > 0 else 0

        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests} ✅")
        print(f"Failed: {failed_tests} ❌")
        print(f"Pass Rate: {pass_rate:.1f}%")
        print()

        # Show failed tests details
        if failed_tests > 0:
            print("❌ FAILED TESTS:")
            print("-" * 30)
            for result in self.test_results:
                if result['status'] == 'FAILED':
                    print(f"• {result['test']}")
                    if result.get('error'):
                        print(f"  Error: {result['error']}")
            print()

        # Show passed tests
        print("✅ PASSED TESTS:")
        print("-" * 30)
        for result in self.test_results:
            if result['status'] == 'PASSED':
                print(f"• {result['test']}")

        print("\n" + "=" * 60)
        print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


async def main():
    try:
        # Setup
        tools = await AdbTools.create()

        api_key = os.getenv('GOOGLE_GENAI_API_KEY')
        if not api_key:
            raise ValueError("Please set GOOGLE_GENAI_API_KEY environment variable")

        llm = GoogleGenAI(
            api_key=api_key,
            model="gemini-2.5-flash"
        )

        # Run comprehensive Flipkart test suite
        test_suite = FlipkartTestSuite(llm, tools)
        await test_suite.run_complete_test_suite()

    except Exception as e:
        print(f"❌ Setup Error: {e}")
        print("Ensure:")
        print("1. Android device connected with Flipkart app installed")
        print("2. GOOGLE_GENAI_API_KEY environment variable set")
        print("3. ADB debugging enabled on device")


if __name__ == "__main__":
    asyncio.run(main())