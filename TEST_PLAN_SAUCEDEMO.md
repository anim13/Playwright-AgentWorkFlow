# SauceDemo E-Commerce Test Plan

## Application Overview

SauceDemo is a sample e-commerce application designed for testing and automation practice. It provides realistic e-commerce functionality including user authentication, product browsing, shopping cart management, and checkout processes. This test plan covers comprehensive testing strategies for functional, non-functional, and automation testing using Playwright, Python, PyTest, and Allure Report integration with GitHub Actions/Jenkins CI/CD pipeline.

## Test Scenarios

### 1. Authentication & Session Management

**Seed:** `tests/auth/seed.spec.ts`

#### 1.1. Valid Login - Standard User

**File:** `tests/auth/valid_login_standard_user.spec.ts`

**Steps:**
  1. Navigate to https://www.saucedemo.com
    - expect: Login page is displayed
    - expect: Username field is visible
    - expect: Password field is visible
    - expect: Login button is visible
  2. Enter username 'standard_user' in username field
    - expect: Username is entered correctly in the field
  3. Enter password 'secret_sauce' in password field
    - expect: Password field is masked with asterisks
  4. Click the Login button
    - expect: User is successfully logged in
    - expect: Redirect to Products page occurs
    - expect: Products inventory page displays with 6 products
  5. Verify session cookie is created
    - expect: Session ID cookie is stored
    - expect: Cookie contains proper session token

#### 1.2. Valid Login - Locked User

**File:** `tests/auth/valid_login_locked_user.spec.ts`

**Steps:**
  1. Navigate to https://www.saucedemo.com
    - expect: Login page is displayed
  2. Enter username 'locked_out_user' in username field
    - expect: Username is entered correctly
  3. Enter password 'secret_sauce' in password field
    - expect: Password is masked
  4. Click the Login button
    - expect: Error message 'Sorry, this user has been locked out' is displayed
    - expect: User is not logged in
    - expect: User remains on login page

#### 1.3. Invalid Credentials - Wrong Password

**File:** `tests/auth/invalid_password.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page is displayed
  2. Enter username 'standard_user'
    - expect: Username is entered
  3. Enter incorrect password 'wrong_password'
    - expect: Password is masked
  4. Click Login button
    - expect: Error message displays: 'Username and password do not match any user in this service'
    - expect: User remains on login page
    - expect: Error message has error icon

#### 1.4. Invalid Credentials - Non-existent User

**File:** `tests/auth/nonexistent_user.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page is displayed
  2. Enter username 'nonexistent_user'
    - expect: Username is entered
  3. Enter password 'secret_sauce'
    - expect: Password is masked
  4. Click Login button
    - expect: Error message displays authentication failure
    - expect: User is not logged in
    - expect: Login page is still displayed

#### 1.5. Empty Username and Password

**File:** `tests/auth/empty_credentials.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page is displayed
  2. Leave username field empty
    - expect: Username field is empty
  3. Leave password field empty
    - expect: Password field is empty
  4. Click Login button
    - expect: Error message 'Username is required' displays
    - expect: Form validation error is shown
    - expect: User remains on login page

#### 1.6. SQL Injection Attempt - Username Field

**File:** `tests/auth/sql_injection_username.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page is displayed
  2. Enter SQL injection payload "' OR '1'='1" in username field
    - expect: Payload is entered as literal string
  3. Enter password 'secret_sauce'
    - expect: Password is entered
  4. Click Login button
    - expect: Authentication fails
    - expect: Error message displays
    - expect: No database error is revealed
    - expect: Application handles input safely

#### 1.7. XSS Attack Attempt - Username Field

**File:** `tests/auth/xss_username.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page is displayed
  2. Enter XSS payload '<script>alert("XSS")</script>' in username field
    - expect: Payload is entered as literal string
    - expect: No script is executed
  3. Enter password 'secret_sauce'
    - expect: Password is entered
  4. Click Login button
    - expect: No JavaScript alert appears
    - expect: No XSS vulnerability is triggered
    - expect: Error message displays normally

#### 1.8. Session Expiration Handling

**File:** `tests/auth/session_expiration.spec.ts`

**Steps:**
  1. Login with valid credentials
    - expect: User is logged in
    - expect: Products page displays
  2. Simulate session expiration by waiting beyond timeout period
    - expect: Session expires after configured timeout
  3. Attempt to navigate to a protected page
    - expect: User is redirected to login page
    - expect: Error message about session expiration displays
    - expect: Protected resources are inaccessible

#### 1.9. Successful Logout

**File:** `tests/auth/logout.spec.ts`

**Steps:**
  1. Login with valid credentials
    - expect: User is logged in
    - expect: Products page displays
  2. Click the menu button (hamburger icon)
    - expect: Menu drops down or slides in
  3. Click Logout option
    - expect: User is logged out
    - expect: Redirect to login page occurs
    - expect: Session cookie is cleared
    - expect: User cannot access protected pages

#### 1.10. Direct Access to Protected Pages Without Login

**File:** `tests/auth/unauthorized_access.spec.ts`

**Steps:**
  1. Navigate directly to inventory page URL without logging in
    - expect: User is redirected to login page
    - expect: Protected page is not accessible

### 2. Product Catalog & Browsing

**Seed:** `tests/catalog/seed.spec.ts`

#### 2.1. View All Products in Inventory

**File:** `tests/catalog/view_all_products.spec.ts`

**Steps:**
  1. Login with 'standard_user' / 'secret_sauce'
    - expect: User is logged in
    - expect: Products page loads
  2. Verify all products display on the page
    - expect: Exactly 6 products are displayed
    - expect: Each product shows image, name, price, and 'Add to cart' button
  3. Scroll down to see all products if needed
    - expect: All 6 products are visible with complete information

#### 2.2. Product Details Display

**File:** `tests/catalog/product_details.spec.ts`

**Steps:**
  1. Login and navigate to products page
    - expect: Products page displays 6 items
  2. Click on first product (Sauce Labs Backpack)
    - expect: Product details page loads
    - expect: Product name displays
    - expect: Product description displays
    - expect: Product price displays
    - expect: Product image displays
  3. Verify product details accuracy
    - expect: Name: 'Sauce Labs Backpack'
    - expect: Price: '$29.99'
    - expect: Description contains product information
    - expect: Image is loaded correctly

#### 2.3. Sort Products - Price Low to High

**File:** `tests/catalog/sort_price_low_high.spec.ts`

**Steps:**
  1. Login and view products page
    - expect: Products are displayed
  2. Click on sort dropdown menu
    - expect: Sort options appear: Name (A to Z), Name (Z to A), Price (low to high), Price (high to low)
  3. Select 'Price (low to high)' option
    - expect: Products re-sort by price ascending
    - expect: Lowest priced item appears first
    - expect: Highest priced item appears last
  4. Verify sort order
    - expect: Products are correctly sorted from lowest to highest price

#### 2.4. Sort Products - Price High to Low

**File:** `tests/catalog/sort_price_high_low.spec.ts`

**Steps:**
  1. Login and view products page
    - expect: Products are displayed
  2. Click sort dropdown
    - expect: Sort menu opens
  3. Select 'Price (high to low)'
    - expect: Products sort by descending price
    - expect: Most expensive item appears first

#### 2.5. Sort Products - Name A to Z

**File:** `tests/catalog/sort_name_a_z.spec.ts`

**Steps:**
  1. Login and view products
    - expect: Products page displays
  2. Click sort dropdown
    - expect: Sort options appear
  3. Select 'Name (A to Z)'
    - expect: Products sort alphabetically by name A to Z

#### 2.6. Sort Products - Name Z to A

**File:** `tests/catalog/sort_name_z_a.spec.ts`

**Steps:**
  1. Login and view products
    - expect: Products page displays
  2. Click sort dropdown
    - expect: Sort menu appears
  3. Select 'Name (Z to A)'
    - expect: Products sort in reverse alphabetical order

#### 2.7. Product Image Display

**File:** `tests/catalog/product_image_display.spec.ts`

**Steps:**
  1. Login and view products page
    - expect: Products page loads
  2. Verify all product images load correctly
    - expect: All 6 product images display
    - expect: Images are not broken
    - expect: Images have correct dimensions
    - expect: Images are properly aligned

#### 2.8. Product Price Display Accuracy

**File:** `tests/catalog/price_display.spec.ts`

**Steps:**
  1. Login and view products
    - expect: Products page displays
  2. Verify each product has correct price displayed
    - expect: Backpack: $29.99
    - expect: Bike Light: $9.99
    - expect: Bolt T-Shirt: $15.99
    - expect: Fleece Jacket: $49.99
    - expect: Onesie: $7.99
    - expect: T-Shirt (Red): $15.99

### 3. Shopping Cart Management

**Seed:** `tests/cart/seed.spec.ts`

#### 3.1. Add Single Product to Cart

**File:** `tests/cart/add_single_product.spec.ts`

**Steps:**
  1. Login with valid credentials
    - expect: User is logged in
    - expect: Products page displays
  2. Click 'Add to cart' button on first product
    - expect: Button text changes to 'Remove'
    - expect: Cart badge appears showing 1 item
  3. Click shopping cart icon
    - expect: Cart page opens
    - expect: Product is listed in cart
    - expect: Quantity shows 1
    - expect: Product price is displayed

#### 3.2. Add Multiple Different Products

**File:** `tests/cart/add_multiple_products.spec.ts`

**Steps:**
  1. Login and view products
    - expect: Products page displays
  2. Add Backpack to cart
    - expect: Add to cart changes to Remove
    - expect: Cart shows 1 item
  3. Add Bike Light to cart
    - expect: Button changes to Remove
    - expect: Cart shows 2 items
  4. Add T-Shirt to cart
    - expect: Cart shows 3 items
  5. Click cart icon
    - expect: Cart displays 3 different products
    - expect: Each product shows correct details

#### 3.3. Add Same Product Multiple Times

**File:** `tests/cart/add_same_product_multiple.spec.ts`

**Steps:**
  1. Login and go to products
    - expect: Products page displays
  2. Click 'Add to cart' for Backpack
    - expect: Item added, button shows Remove
  3. Go to product details for Backpack
    - expect: Product detail page loads
  4. Click 'Add to cart' button again
    - expect: Product quantity in cart increases to 2
    - expect: Cart badge shows 2 items (or appropriate count)

#### 3.4. Remove Product from Cart

**File:** `tests/cart/remove_product.spec.ts`

**Steps:**
  1. Add multiple products to cart
    - expect: Cart shows multiple items
  2. Click shopping cart icon
    - expect: Cart page displays with products
  3. Click 'Remove' button on one product
    - expect: Product is removed from cart
    - expect: Cart count decrements
    - expect: Removed product is no longer in cart list

#### 3.5. Update Product Quantity in Cart

**File:** `tests/cart/update_quantity.spec.ts`

**Steps:**
  1. Add product to cart
    - expect: Product is in cart
  2. Open cart
    - expect: Cart page displays
  3. Verify quantity display for the product
    - expect: Quantity field or indicator is visible
    - expect: Quantity shows correct count

#### 3.6. Cart Persistence After Logout

**File:** `tests/cart/cart_persistence.spec.ts`

**Steps:**
  1. Add products to cart
    - expect: Products are in cart
  2. Logout from application
    - expect: User is logged out
  3. Login again with same user
    - expect: Products remain in cart
    - expect: Cart contents are preserved

#### 3.7. Continue Shopping from Cart

**File:** `tests/cart/continue_shopping.spec.ts`

**Steps:**
  1. Add products to cart
    - expect: Products in cart
  2. Click shopping cart icon to view cart
    - expect: Cart page displays
  3. Click 'Continue Shopping' button
    - expect: User returns to products page
    - expect: Cart items are retained
    - expect: Can add more products

#### 3.8. Empty Cart Display

**File:** `tests/cart/empty_cart.spec.ts`

**Steps:**
  1. Login without adding any items to cart
    - expect: Cart badge not visible or shows 0
  2. Click shopping cart icon
    - expect: Cart page displays
    - expect: Message 'Your cart is empty' or similar displays
    - expect: No products listed

### 4. Checkout Process

**Seed:** `tests/checkout/seed.spec.ts`

#### 4.1. Complete Checkout - Valid Information

**File:** `tests/checkout/complete_checkout_valid.spec.ts`

**Steps:**
  1. Login and add products to cart
    - expect: Products are in cart
  2. Click shopping cart icon
    - expect: Cart page displays
  3. Click 'Checkout' button
    - expect: Checkout page loads
    - expect: Personal information form displays
  4. Enter first name 'John'
    - expect: First name is entered
  5. Enter last name 'Doe'
    - expect: Last name is entered
  6. Enter zip code '12345'
    - expect: Zip code is entered
  7. Click 'Continue' button
    - expect: Checkout overview page displays
    - expect: Products listed with prices
    - expect: Cart total is calculated
  8. Click 'Finish' button
    - expect: Order is completed
    - expect: Confirmation page displays
    - expect: Message 'Thank you for your order' appears

#### 4.2. Checkout - Empty First Name

**File:** `tests/checkout/empty_first_name.spec.ts`

**Steps:**
  1. Add products to cart and proceed to checkout
    - expect: Checkout form displays
  2. Leave first name empty
    - expect: First name field is blank
  3. Enter last name and zip code
    - expect: Last name and zip code are entered
  4. Click Continue
    - expect: Error message 'First Name is required' displays
    - expect: User remains on checkout page

#### 4.3. Checkout - Empty Last Name

**File:** `tests/checkout/empty_last_name.spec.ts`

**Steps:**
  1. Proceed to checkout form
    - expect: Checkout form displays
  2. Enter first name and zip code but leave last name empty
    - expect: First name and zip entered, last name blank
  3. Click Continue
    - expect: Error message 'Last Name is required' displays

#### 4.4. Checkout - Empty Postal Code

**File:** `tests/checkout/empty_postal_code.spec.ts`

**Steps:**
  1. Go to checkout form
    - expect: Checkout form displays
  2. Enter first name and last name but leave postal code empty
    - expect: Names entered, zip code blank
  3. Click Continue
    - expect: Error message 'Postal Code is required' displays

#### 4.5. Checkout - All Fields Empty

**File:** `tests/checkout/all_fields_empty.spec.ts`

**Steps:**
  1. Navigate to checkout form
    - expect: Checkout form displays
  2. Leave all fields empty
    - expect: All form fields are blank
  3. Click Continue
    - expect: Validation error displays
    - expect: User cannot proceed

#### 4.6. Checkout - Invalid Postal Code Format

**File:** `tests/checkout/invalid_postal_code.spec.ts`

**Steps:**
  1. Go to checkout form
    - expect: Form displays
  2. Enter first name 'John', last name 'Doe', postal code 'ABC'
    - expect: Information is entered
  3. Click Continue
    - expect: Form accepts input or shows validation message if applicable

#### 4.7. Checkout Overview - Item Details

**File:** `tests/checkout/overview_item_details.spec.ts`

**Steps:**
  1. Complete checkout form with valid data
    - expect: Overview page loads
  2. Verify all added products display on overview
    - expect: Each product shows name, description, price, and quantity
  3. Verify item subtotal is correct
    - expect: Item total calculation is accurate

#### 4.8. Checkout Overview - Tax and Total Calculation

**File:** `tests/checkout/tax_total_calculation.spec.ts`

**Steps:**
  1. Complete checkout form
    - expect: Overview page displays
  2. Verify subtotal, tax, and total are displayed
    - expect: Subtotal is shown
    - expect: Tax is calculated (typically 8%)
    - expect: Total reflects subtotal + tax
  3. Verify calculation accuracy
    - expect: Math is correct: Total = Subtotal + Tax

#### 4.9. Cancel Checkout - Go Back

**File:** `tests/checkout/cancel_checkout.spec.ts`

**Steps:**
  1. Add products and go to checkout
    - expect: Checkout form displays
  2. Click 'Cancel' or back button
    - expect: User returns to cart page or products page
    - expect: Checkout is cancelled
    - expect: Cart items remain

#### 4.10. Order Confirmation Page

**File:** `tests/checkout/order_confirmation.spec.ts`

**Steps:**
  1. Complete entire checkout process
    - expect: Order is submitted
  2. Verify confirmation page displays
    - expect: 'Thank you for your order' message appears
    - expect: Order number or confirmation message is shown
    - expect: 'Back Home' button is available
  3. Click 'Back Home' button
    - expect: User returns to products page
    - expect: Cart is cleared

### 5. UI & Usability Testing

**Seed:** `tests/ui/seed.spec.ts`

#### 5.1. Navigation Menu Consistency

**File:** `tests/ui/navigation_consistency.spec.ts`

**Steps:**
  1. Login to application
    - expect: Main page displays with menu
  2. Verify menu icon (hamburger) is present and clickable
    - expect: Menu icon is visible
    - expect: Menu toggles when clicked
  3. Open menu and verify menu items
    - expect: Menu displays options like All Items, About, Logout, Reset App State
    - expect: All menu items are clickable

#### 5.2. Error Message Display & Clarity

**File:** `tests/ui/error_messages.spec.ts`

**Steps:**
  1. Attempt invalid login with wrong password
    - expect: Error message displays clearly
    - expect: Error is visible and readable
    - expect: Error message is specific about the issue
  2. Attempt empty field submission on checkout
    - expect: Error messages are displayed for each empty field
    - expect: Errors are specific and actionable

#### 5.3. Button States and Feedback

**File:** `tests/ui/button_states.spec.ts`

**Steps:**
  1. Add product to cart
    - expect: 'Add to cart' button changes to 'Remove'
    - expect: Visual feedback confirms action
  2. Hover over buttons
    - expect: Buttons show hover state (color change, cursor pointer, etc.)
    - expect: Visual feedback is clear
  3. Click disable-able buttons after removing all cart items
    - expect: Checkout button becomes disabled or hidden when cart is empty

#### 5.4. Page Load Performance

**File:** `tests/ui/page_load_performance.spec.ts`

**Steps:**
  1. Navigate to home page
    - expect: Page loads within 3 seconds
    - expect: Critical elements load first
  2. Navigate between pages (products, cart, checkout)
    - expect: Each page loads quickly (< 2 seconds per page)

#### 5.5. Responsive Layout - Desktop

**File:** `tests/ui/responsive_desktop.spec.ts`

**Steps:**
  1. View application at 1920x1080 resolution
    - expect: Layout is properly displayed
    - expect: All elements are visible
    - expect: No horizontal scrolling needed
  2. View at 1366x768 resolution
    - expect: Layout adapts properly
    - expect: Content is readable
    - expect: No overlapping elements

#### 5.6. Responsive Layout - Tablet

**File:** `tests/ui/responsive_tablet.spec.ts`

**Steps:**
  1. View application at tablet resolution 768x1024
    - expect: Layout is responsive
    - expect: Elements are properly sized for tablet
    - expect: Touch targets are appropriate size

#### 5.7. Responsive Layout - Mobile

**File:** `tests/ui/responsive_mobile.spec.ts`

**Steps:**
  1. View application at mobile resolution 375x667
    - expect: Layout is mobile-optimized
    - expect: Menu adapts to mobile view
    - expect: Products stack vertically
  2. Verify touch interactions work
    - expect: Buttons are easily tappable
    - expect: No horizontal overflow
    - expect: Text is readable

#### 5.8. Form Field Validation

**File:** `tests/ui/form_validation.spec.ts`

**Steps:**
  1. Enter invalid email format in any email field (if present)
    - expect: Validation message appears
    - expect: Form highlights invalid field
  2. Enter special characters in name fields
    - expect: Application handles input appropriately
    - expect: No form crashes

### 6. Security Testing

**Seed:** `tests/security/seed.spec.ts`

#### 6.1. HTTPS Connection Validation

**File:** `tests/security/https_validation.spec.ts`

**Steps:**
  1. Navigate to https://www.saucedemo.com
    - expect: Connection is secure (HTTPS)
    - expect: SSL certificate is valid
    - expect: No security warnings appear
    - expect: URL shows padlock icon

#### 6.2. Password Field Masking

**File:** `tests/security/password_masking.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Login page displays
  2. Type password 'secret_sauce' in password field
    - expect: Password is masked with asterisks or dots
    - expect: Actual password is not visible in plain text

#### 6.3. Session Token Handling

**File:** `tests/security/session_token_handling.spec.ts`

**Steps:**
  1. Login to application
    - expect: Session token is created
    - expect: Token is secure and random
  2. Inspect session cookie
    - expect: HttpOnly flag is set
    - expect: Secure flag is set for HTTPS
    - expect: SameSite policy is configured

#### 6.4. CSRF Protection

**File:** `tests/security/csrf_protection.spec.ts`

**Steps:**
  1. Login and perform state-changing action (add to cart)
    - expect: Action succeeds with proper session
  2. Verify CSRF tokens are used in forms
    - expect: Forms contain CSRF tokens
    - expect: Cross-site requests are protected

#### 6.5. Authentication Bypass Attempts

**File:** `tests/security/auth_bypass.spec.ts`

**Steps:**
  1. Attempt to access protected page by modifying URL
    - expect: Access is denied
    - expect: User is redirected to login
  2. Attempt to bypass login by modifying session cookie
    - expect: Invalid session is rejected
    - expect: User must login again

#### 6.6. Sensitive Data Not in URLs

**File:** `tests/security/sensitive_data_urls.spec.ts`

**Steps:**
  1. Navigate through application and check URLs
    - expect: Passwords are never in URL parameters
    - expect: Session IDs are secure
    - expect: No sensitive data exposed in browser history

#### 6.7. Security Headers Validation

**File:** `tests/security/security_headers.spec.ts`

**Steps:**
  1. Navigate to application
    - expect: Content-Security-Policy header is present
    - expect: X-Frame-Options header is set
    - expect: X-Content-Type-Options header is present

### 7. Accessibility Testing

**Seed:** `tests/accessibility/seed.spec.ts`

#### 7.1. Keyboard Navigation - Login

**File:** `tests/accessibility/keyboard_navigation_login.spec.ts`

**Steps:**
  1. Navigate to login page
    - expect: Page displays
  2. Use Tab key to navigate through form fields
    - expect: Tab moves through username field → password field → login button
    - expect: Focus indicator is visible on each element
  3. Fill form using keyboard only
    - expect: Can enter username, password, and submit using Tab and Enter keys

#### 7.2. Keyboard Navigation - Products

**File:** `tests/accessibility/keyboard_navigation_products.spec.ts`

**Steps:**
  1. Login and view products page
    - expect: Products page displays
  2. Use Tab key to navigate products
    - expect: Can tab through each product
    - expect: Add to cart button is accessible via keyboard
  3. Use Enter to add product to cart
    - expect: Product is added via keyboard only

#### 7.3. Screen Reader Compatibility - Login

**File:** `tests/accessibility/screen_reader_login.spec.ts`

**Steps:**
  1. Open login page with screen reader
    - expect: Page title is announced
    - expect: Form labels are announced clearly
  2. Navigate through form fields
    - expect: Each field is announced with its label
    - expect: Field type is announced (text input, password input)
    - expect: Buttons are identified as buttons

#### 7.4. Screen Reader Compatibility - Products

**File:** `tests/accessibility/screen_reader_products.spec.ts`

**Steps:**
  1. View products page with screen reader
    - expect: Products are announced
    - expect: Product names, prices, and buttons are readable
    - expect: Product structure is clear

#### 7.5. Color Contrast Compliance

**File:** `tests/accessibility/color_contrast.spec.ts`

**Steps:**
  1. Inspect text color contrast throughout application
    - expect: All text has WCAG AA compliant contrast ratio (at least 4.5:1 for normal text)
    - expect: Button text has sufficient contrast

#### 7.6. Alt Text on Images

**File:** `tests/accessibility/alt_text_images.spec.ts`

**Steps:**
  1. Inspect product images
    - expect: All product images have descriptive alt text
    - expect: Alt text describes the product

#### 7.7. Form Label Association

**File:** `tests/accessibility/form_label_association.spec.ts`

**Steps:**
  1. Inspect login form
    - expect: Username label is properly associated with input field
    - expect: Password label is associated with password field
  2. Inspect checkout form
    - expect: All fields have associated labels
    - expect: Labels are programmatically connected to inputs

#### 7.8. Focus Management

**File:** `tests/accessibility/focus_management.spec.ts`

**Steps:**
  1. Tab through pages
    - expect: Focus indicator is always visible
    - expect: Focus order is logical
    - expect: Focus is not trapped in any component
  2. Open modal or menu
    - expect: Focus is managed properly when opening overlays
    - expect: Focus returns to trigger button when closing

### 8. Cross-Browser & Device Testing

**Seed:** `tests/crossbrowser/seed.spec.ts`

#### 8.1. Chrome Browser - Full Flow

**File:** `tests/crossbrowser/chrome_full_flow.spec.ts`

**Steps:**
  1. Open application in Chrome
    - expect: Application loads correctly
  2. Execute complete user flow: login, browse, add to cart, checkout
    - expect: All functionality works
    - expect: No console errors
    - expect: Page renders correctly

#### 8.2. Firefox Browser - Full Flow

**File:** `tests/crossbrowser/firefox_full_flow.spec.ts`

**Steps:**
  1. Open application in Firefox
    - expect: Application loads correctly
  2. Execute complete user flow
    - expect: All features work in Firefox
    - expect: No rendering issues
    - expect: Performance is acceptable

#### 8.3. Edge Browser - Full Flow

**File:** `tests/crossbrowser/edge_full_flow.spec.ts`

**Steps:**
  1. Open application in Edge
    - expect: Application loads
  2. Complete user workflow
    - expect: All functionality works in Edge
    - expect: No compatibility issues

#### 8.4. Safari Browser - Full Flow

**File:** `tests/crossbrowser/safari_full_flow.spec.ts`

**Steps:**
  1. Open application in Safari
    - expect: Application loads correctly
  2. Execute complete workflow
    - expect: Features work in Safari
    - expect: No visual glitches
    - expect: Performance is good

#### 8.5. Mobile Device - iOS

**File:** `tests/crossbrowser/mobile_ios.spec.ts`

**Steps:**
  1. Open application on iOS device/simulator
    - expect: Page loads with mobile layout
    - expect: Touch interactions work
  2. Complete workflow on mobile
    - expect: All features accessible on mobile
    - expect: No horizontal scrolling
    - expect: Touch targets are appropriate

#### 8.6. Mobile Device - Android

**File:** `tests/crossbrowser/mobile_android.spec.ts`

**Steps:**
  1. Open application on Android device/emulator
    - expect: Mobile layout displays
    - expect: Touch works correctly
  2. Execute workflow on Android
    - expect: All features work on Android
    - expect: Layout is responsive
    - expect: No issues specific to Android

### 9. Performance Testing

**Seed:** `tests/performance/seed.spec.ts`

#### 9.1. Login Page Load Time

**File:** `tests/performance/login_page_load_time.spec.ts`

**Steps:**
  1. Navigate to login page and measure load time
    - expect: Page loads within 2 seconds
    - expect: First Contentful Paint (FCP) < 1.5 seconds
    - expect: Largest Contentful Paint (LCP) < 2 seconds

#### 9.2. Products Page Load Time

**File:** `tests/performance/products_page_load_time.spec.ts`

**Steps:**
  1. Login and navigate to products page, measure load time
    - expect: Products page loads within 2.5 seconds
    - expect: All 6 products are rendered
    - expect: Images are loaded

#### 9.3. Cart Page Load Time

**File:** `tests/performance/cart_page_load_time.spec.ts`

**Steps:**
  1. Add items to cart and open cart page, measure load time
    - expect: Cart page loads within 1.5 seconds
    - expect: Cart items display immediately

#### 9.4. Add to Cart Response Time

**File:** `tests/performance/add_to_cart_response.spec.ts`

**Steps:**
  1. Click add to cart button and measure response time
    - expect: Button updates within 500ms
    - expect: Cart badge updates immediately
    - expect: No noticeable delay

#### 9.5. Checkout Page Response Time

**File:** `tests/performance/checkout_response_time.spec.ts`

**Steps:**
  1. Proceed to checkout and measure page load
    - expect: Checkout page loads within 2 seconds
    - expect: Form is ready for input

#### 9.6. Concurrent User Load Test

**File:** `tests/performance/concurrent_users.spec.ts`

**Steps:**
  1. Simulate 50 concurrent users on the application
    - expect: Application remains responsive
    - expect: Page load times < 5 seconds for all users
    - expect: No timeouts or errors

#### 9.7. Network Throttling - Slow 3G

**File:** `tests/performance/network_slow_3g.spec.ts`

**Steps:**
  1. Enable 3G throttling and navigate through application
    - expect: Application remains usable
    - expect: Critical elements load first
    - expect: User can complete workflows

#### 9.8. Network Throttling - Fast 4G

**File:** `tests/performance/network_fast_4g.spec.ts`

**Steps:**
  1. Enable 4G throttling and complete workflow
    - expect: Application is responsive
    - expect: Pages load within acceptable time
