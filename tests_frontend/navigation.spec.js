// @ts-check
const { test, expect, devices } = require('@playwright/test');

test.describe('Navigation - Mobile Menu', () => {
  test('mobile navigation toggle opens and closes the menu', async ({ browser }) => {
    const context = await browser.newContext({ ...devices['Pixel 5'] });
    const page = await context.newPage();

    await page.goto('/');

    const toggle = page.locator('#mobile-menu-toggle');
    const menu = page.locator('#mobile-menu');

    await expect(toggle).toBeVisible();
    await expect(menu).toBeHidden();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');

    await toggle.click();

    await expect(menu).toBeVisible();
    await expect(toggle).toHaveAttribute('aria-expanded', 'true');

    await toggle.click();

    await expect(menu).toBeHidden();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');

    await context.close();
  });
});

test.describe('Navigation - New Routes', () => {
  test.beforeEach(async ({ page }, testInfo) => {
    if (testInfo.project.name === 'chromium-mobile') {
      test.skip();
    }

    await page.goto('/');
  });

  test('blog link in navigation is present and clickable', async ({ page }) => {
    // Check that Blog link exists in navigation
    const blogLink = page.locator('nav a[href="/posts/"]');
    await expect(blogLink).toBeVisible();
    await expect(blogLink).toHaveText('Blog');
  });

  test('blog page loads correctly', async ({ page }) => {
    await page.goto('/posts/');
    
    // Check page loads with expected content
    await expect(page).toHaveTitle(/Blog|Journey|A-to-Z/i);
    
    // Check for blog list structure
    const body = await page.locator('body').textContent();
    expect(body).toBeTruthy();
  });

  test('clicking blog link navigates to blog page', async ({ page }) => {
    await page.goto('/');
    
    // Click Blog link in navigation
    await page.click('nav a[href="/posts/"]');
    
    // Should navigate to /posts/
    await page.waitForURL(/\/posts\//);
    expect(page.url()).toMatch(/\/posts\//);
  });

  test('newsletter link in navigation is present and clickable', async ({ page }) => {
    await page.goto('/');
    
    // Check that Newsletter link exists in navigation
    const newsletterLink = page.locator('nav a[href="/newsletter/"]');
    await expect(newsletterLink).toBeVisible();
    await expect(newsletterLink).toHaveText('Newsletter');
  });

  test('newsletter page loads correctly with Subscribe on Medium CTA', async ({ page }) => {
    await page.goto('/newsletter/');
    
    // Check page loads
    await expect(page).toHaveTitle(/Newsletter/i);
    
    // Check for content and Subscribe on Medium CTA
    const body = await page.locator('body').textContent();
    expect(body).toBeTruthy();

    const ctaLink = page.locator('a[href="https://medium.com/cncf-landscape-a-to-z/newsletter"]');
    await expect(ctaLink).toBeVisible();
    await expect(ctaLink).toContainText('Subscribe on Medium');
    await expect(ctaLink).toHaveAttribute('target', '_blank');
    await expect(ctaLink).toHaveAttribute('rel', 'noopener noreferrer');

    const archive = page.locator('#newsletter-archive');
    await expect(archive).toBeVisible();
    await expect(archive).toContainText('Published Issues');
  });

  test('clicking newsletter link navigates to newsletter page', async ({ page }) => {
    await page.goto('/');
    
    // Click Newsletter link in navigation
    await page.click('nav a[href="/newsletter/"]');
    
    // Should navigate to /newsletter/
    await page.waitForURL(/\/newsletter\//);
    expect(page.url()).toMatch(/\/newsletter\//);
  });

  test('newsletter-preview redirects to newsletter page', async ({ page }) => {
    await page.goto('/newsletter-preview/');
    await page.waitForURL(/\/newsletter\//);
    expect(page.url()).toMatch(/\/newsletter\//);
  });

  test('my watchlist link in navigation is present and clickable', async ({ page }) => {
    await page.goto('/');
    
    // Check that My Watchlist link exists in navigation
    const watchlistLink = page.locator('nav a[href="/watchlist-preview/"]');
    await expect(watchlistLink).toBeVisible();
    await expect(watchlistLink).toHaveText('My Watchlist');
  });

  test('my watchlist preview page loads correctly', async ({ page }) => {
    await page.goto('/watchlist-preview/');
    
    // Check page loads
    await expect(page).toHaveTitle(/Watchlist|Preview/i);
    
    // Check for content
    const body = await page.locator('body').textContent();
    expect(body).toBeTruthy();
  });

  test('clicking my watchlist link navigates to watchlist preview page', async ({ page }) => {
    await page.goto('/');
    
    // Click My Watchlist link in navigation
    await page.click('nav a[href="/watchlist-preview/"]');
    
    // Should navigate to /watchlist-preview/
    await page.waitForURL(/\/watchlist-preview\//);
    expect(page.url()).toMatch(/\/watchlist-preview\//);
  });

  test('all navigation links are accessible from any page', async ({ page }) => {
    // Start from blog page
    await page.goto('/posts/');
    
    // Navigation should still be present
    const blogLink = page.locator('nav a[href="/posts/"]');
    await expect(blogLink).toBeVisible();
    
    const newsletterLink = page.locator('nav a[href="/newsletter/"]');
    await expect(newsletterLink).toBeVisible();
    
    const watchlistLink = page.locator('nav a[href="/watchlist-preview/"]');
    await expect(watchlistLink).toBeVisible();
  });
});
