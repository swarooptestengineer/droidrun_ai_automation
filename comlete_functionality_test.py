import asyncio
import os
from llama_index.llms.google_genai import GoogleGenAI
from droidrun import DroidAgent, AdbTools
import time


class ComprehensiveFlipkartTester:
    def __init__(self, llm, tools):
        self.llm = llm
        self.tools = tools
        self.test_results = []
        self.request_count = 0

    async def run_detailed_test(self, category, test_name, goal, timeout=180):
        """Run individual test with detailed logging"""
        print(f"\n{'=' * 60}")
        print(f"🧪 {category} - {test_name}")
        print(f"Goal: {goal}")
        print(f"Request #{self.request_count + 1}/250")
        print("-" * 60)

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
            self.request_count += 1

            status = "✅ PASSED" if result['success'] else "❌ FAILED"
            print(f"Result: {status}")

            if result.get('output'):
                print(f"Output: {result['output']}")
            if result.get('error'):
                print(f"Error: {result['error']}")

            self.test_results.append({
                'category': category,
                'test': test_name,
                'status': 'PASSED' if result['success'] else 'FAILED',
                'output': result.get('output', ''),
                'error': result.get('error', '')
            })

            return result['success']

        except Exception as e:
            print(f"❌ FAILED - Exception: {str(e)}")
            self.test_results.append({
                'category': category,
                'test': test_name,
                'status': 'FAILED',
                'error': str(e)
            })
            return False

    async def test_search_functionality(self):
        """Comprehensive search functionality testing"""
        print(f"\n🔍 TESTING SEARCH FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "SEARCH", "Search Bar Access",
            "Locate and tap the search bar at the top of Flipkart home screen, verify it becomes active and keyboard appears"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SEARCH", "Text Input & Suggestions",
            "Type 'iPhone' in the search bar character by character, verify auto-suggestions appear below as you type"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SEARCH", "Search Execution",
            "Press search button or enter key after typing 'iPhone', verify search results page loads with relevant iPhone products"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SEARCH", "Search Results Verification",
            "On search results page, verify multiple iPhone products are displayed with images, prices, ratings, and product names"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SEARCH", "Voice Search Test",
            "Go back to home screen, tap voice search icon (microphone) if available, test voice search functionality"
        )

    async def test_category_functionality(self):
        """Comprehensive category browsing testing"""
        print(f"\n📱 TESTING CATEGORY FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "CATEGORY", "Category Tab Access",
            "Tap on Categories tab in bottom navigation, verify categories page loads with different product categories"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CATEGORY", "Electronics Category",
            "Find and tap on Electronics category, verify it expands or navigates to electronics subcategories"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CATEGORY", "Mobile Phones Subcategory",
            "In Electronics, find and tap Mobile Phones subcategory, verify mobile phones listing page loads"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CATEGORY", "Category Product Display",
            "On mobile phones category page, verify products are displayed with images, names, prices, and ratings"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CATEGORY", "Category Scrolling",
            "Scroll down through mobile phones category to load more products, verify infinite scrolling or pagination works"
        )

    async def test_product_functionality(self):
        """Comprehensive product viewing and interaction testing"""
        print(f"\n🛍️ TESTING PRODUCT FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "PRODUCT", "Product Selection",
            "From any product listing (search results or category), tap on a product to open product details page"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "PRODUCT", "Product Images Gallery",
            "On product details page, tap on product images to view in full screen, swipe through multiple product images"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "PRODUCT", "Product Information Scroll",
            "Scroll down through product details page to view specifications, features, and product description completely"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "PRODUCT", "Product Reviews Section",
            "Scroll to reviews section, tap on reviews to expand, verify customer ratings and review text are visible"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "PRODUCT", "Similar Products",
            "Find similar products or 'You might also like' section, verify related products are displayed with prices"
        )

    async def test_cart_functionality(self):
        """Comprehensive cart functionality testing"""
        print(f"\n🛒 TESTING CART FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "CART", "Add to Cart Basic",
            "On any product details page, locate and tap 'Add to Cart' button, verify success message appears and cart icon updates"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CART", "Cart Icon Verification",
            "After adding product to cart, verify cart icon in top-right shows item count (like '1' or red dot)"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CART", "Cart Page Access",
            "Tap on cart icon to open cart page, verify added product appears in cart with correct image, name, and price"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CART", "Quantity Modification",
            "In cart page, find quantity controls (+/-), tap to increase/decrease quantity, verify price updates accordingly"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CART", "Cart Price Calculation",
            "Verify cart shows correct subtotal, any discounts applied, delivery charges, and final total amount"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "CART", "Remove from Cart",
            "Find remove/delete option for cart item, tap to remove, verify item is removed and cart updates"
        )

    async def test_wishlist_functionality(self):
        """Comprehensive wishlist functionality testing"""
        print(f"\n❤️ TESTING WISHLIST FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "WISHLIST", "Add to Wishlist",
            "On any product page, find heart icon or 'Add to Wishlist' button, tap it, verify success message"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "WISHLIST", "Wishlist Access",
            "Navigate to My Account section, find Wishlist option, tap to open wishlist page"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "WISHLIST", "Wishlist Items Display",
            "In wishlist page, verify saved products are displayed with images, names, current prices, and availability"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "WISHLIST", "Move to Cart from Wishlist",
            "From wishlist, find option to move item to cart, tap it, verify item moves to cart successfully"
        )

    async def test_navigation_functionality(self):
        """Comprehensive navigation and UI testing"""
        print(f"\n🧭 TESTING NAVIGATION FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "NAVIGATION", "Bottom Navigation Tabs",
            "Test all bottom navigation tabs: Home, Categories, Notifications, Account - tap each and verify they load correctly"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "NAVIGATION", "Back Button Navigation",
            "Navigate deep into app: Home→Categories→Products→Product Details, then use back button to navigate backwards"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "NAVIGATION", "Menu Drawer/Hamburger",
            "Find and tap hamburger menu or side menu icon, verify side menu opens with various options"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "NAVIGATION", "Search to Home Navigation",
            "From search results page, tap Flipkart logo or Home icon to return to home screen, verify it loads"
        )

    async def test_scrolling_functionality(self):
        """Comprehensive scrolling and UI interaction testing"""
        print(f"\n📜 TESTING SCROLLING FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "SCROLLING", "Home Screen Scroll",
            "On home screen, scroll down through banners, deals, and product recommendations, verify smooth scrolling"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SCROLLING", "Product List Scroll",
            "In any product category or search results, scroll through multiple products, verify infinite scroll or pagination"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SCROLLING", "Product Details Scroll",
            "On product details page, scroll through entire content: images, specs, reviews, related products"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "SCROLLING", "Horizontal Scroll Test",
            "Find any horizontal scrollable section (like deals banner), swipe left and right to test horizontal scrolling"
        )

    async def test_account_functionality(self):
        """Comprehensive account section testing"""
        print(f"\n👤 TESTING ACCOUNT FUNCTIONALITY")
        print("=" * 60)

        await self.run_detailed_test(
            "ACCOUNT", "Account Tab Access",
            "Tap on Account/Profile tab in bottom navigation, verify account page loads with user options"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "ACCOUNT", "Orders Section",
            "In account section, find and tap 'My Orders' or 'Orders', verify orders page loads (even if empty)"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "ACCOUNT", "Profile Information",
            "Check if profile information section is accessible, verify basic profile details can be viewed"
        )

        await asyncio.sleep(3)

        await self.run_detailed_test(
            "ACCOUNT", "Settings/Preferences",
            "Look for Settings or Preferences option in account section, tap to verify settings page loads"
        )

    async def run_comprehensive_tests(self):
        """Execute all comprehensive functionality tests"""
        print("🛒 FLIPKART COMPREHENSIVE FUNCTIONALITY TESTING")
        print("=" * 80)
        print("🎯 Testing each functionality with detailed positive test scenarios")
        print("⚠️ Using Google Gemini API - Monitoring quota usage")
        print("=" * 80)

        # Test all functionality categories
        await self.test_search_functionality()
        await self.test_category_functionality()
        await self.test_product_functionality()
        await self.test_cart_functionality()
        await self.test_wishlist_functionality()
        await self.test_navigation_functionality()
        await self.test_scrolling_functionality()
        await self.test_account_functionality()

        # Generate comprehensive report
        self.generate_comprehensive_report()

    def generate_comprehensive_report(self):
        """Generate detailed test results report by category"""
        print("\n" + "=" * 80)
        print("📊 COMPREHENSIVE FLIPKART TESTING RESULTS")
        print("=" * 80)

        # Overall statistics
        total_tests = len(self.test_results)
        passed_tests = sum(1 for r in self.test_results if r['status'] == 'PASSED')
        failed_tests = total_tests - passed_tests
        pass_rate = (passed_tests / total_tests) * 100 if total_tests > 0 else 0

        print(f"📈 OVERALL RESULTS:")
        print(f"   Total Tests: {total_tests}")
        print(f"   Passed: {passed_tests} ✅")
        print(f"   Failed: {failed_tests} ❌")
        print(f"   Success Rate: {pass_rate:.1f}%")
        print(f"   API Requests Used: {self.request_count}/250")

        # Results by category
        categories = {}
        for result in self.test_results:
            cat = result['category']
            if cat not in categories:
                categories[cat] = {'passed': 0, 'failed': 0, 'tests': []}

            if result['status'] == 'PASSED':
                categories[cat]['passed'] += 1
            else:
                categories[cat]['failed'] += 1
            categories[cat]['tests'].append(result)

        print(f"\n📋 RESULTS BY FUNCTIONALITY:")
        print("-" * 60)

        for category, data in categories.items():
            total_cat = data['passed'] + data['failed']
            cat_rate = (data['passed'] / total_cat) * 100 if total_cat > 0 else 0
            status_emoji = "✅" if cat_rate >= 80 else "⚠️" if cat_rate >= 60 else "❌"

            print(f"{status_emoji} {category}: {data['passed']}/{total_cat} ({cat_rate:.1f}%)")

            # Show failed tests for this category
            failed_in_cat = [t for t in data['tests'] if t['status'] == 'FAILED']
            if failed_in_cat:
                for test in failed_in_cat:
                    print(f"   ❌ {test['test']}")

        print("\n" + "=" * 80)

        # Recommendations
        if pass_rate >= 90:
            print("🎉 EXCELLENT! Flipkart app is functioning exceptionally well!")
        elif pass_rate >= 80:
            print("✅ GREAT! Most functionality is working properly with minor issues!")
        elif pass_rate >= 70:
            print("👍 GOOD! Core functionality works but some improvements needed!")
        elif pass_rate >= 50:
            print("⚠️ MODERATE! Several issues detected - review failed tests!")
        else:
            print("❌ CRITICAL! Major functionality issues found - needs investigation!")

        remaining_quota = max(0, 250 - self.request_count)
        print(f"📊 Remaining daily quota: {remaining_quota} requests")
        print("=" * 80)


async def main():
    try:
        print("🛒 FLIPKART COMPREHENSIVE FUNCTIONALITY TESTER")
        print("=" * 60)

        # Verify API setup
        api_key = os.getenv('GOOGLE_GENAI_API_KEY')
        if not api_key:
            print("❌ No GOOGLE_GENAI_API_KEY found")
            print("🔧 Get API key from: https://aistudio.google.com/")
            return

        if not api_key.startswith('AIza'):
            print("❌ Google API key should start with 'AIza'")
            return

        print(f"✅ Google API key found: {api_key[:20]}...")

        # Setup Google Gemini
        print("🤖 Initializing Google Gemini...")
        llm = GoogleGenAI(
            api_key=api_key,
            model="gemini-2.5-flash",
            timeout=60
        )

        # Test API connection
        print("🔌 Testing Google Gemini API...")
        response = await llm.acomplete("Say 'Ready for comprehensive testing'")
        print(f"✅ API Response: {response.text}")

        # Setup Android device
        print("📱 Connecting to Android device...")
        tools = await AdbTools.create()
        print("✅ Device connected!")

        # Run comprehensive tests
        tester = ComprehensiveFlipkartTester(llm, tools)
        await tester.run_comprehensive_tests()

    except Exception as e:
        print(f"❌ Setup Error: {e}")
        print("\n🔧 SETUP CHECKLIST:")
        print("1. Get API key: https://aistudio.google.com/")
        print("2. Set environment: export GOOGLE_GENAI_API_KEY='AIza...'")
        print("3. Install: pip install llama-index-llms-google-genai")
        print("4. Connect Android device with USB debugging")
        print("5. Install Flipkart app on device")
        print("6. Ensure device screen is unlocked during testing")

    finally:
        # Clean up resources
        if 'tools' in locals():
            try:
                del tools
            except:
                pass


if __name__ == "__main__":
    asyncio.run(main())