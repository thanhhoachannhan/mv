import { test, expect } from '@playwright/test';

test.describe('Authentication Flow', () => {
  test('should register new user', async ({ page }) => {
    await page.goto('/register');
    
    // Fill registration form
    await page.fill('[name="first_name"]', 'Test');
    await page.fill('[name="last_name"]', 'User');
    await page.fill('[name="email"]', `test${Date.now()}@example.com`);
    await page.fill('[name="username"]', `testuser${Date.now()}`);
    await page.fill('[name="password"]', 'TestPass123');
    
    // Submit form
    await page.click('button[type="submit"]');
    
    // Should redirect to login or show success
    await page.waitForTimeout(2000);
    const url = page.url();
    expect(url).toContain('/login');
  });

  test('should login with valid credentials', async ({ page }) => {
    // First register a user
    await page.goto('/register');
    const username = `user${Date.now()}`;
    const password = 'TestPass123';
    
    await page.fill('[name="first_name"]', 'Test');
    await page.fill('[name="last_name"]', 'User');
    await page.fill('[name="email"]', `${username}@test.com`);
    await page.fill('[name="username"]', username);
    await page.fill('[name="password"]', password);
    await page.click('button[type="submit"]');
    
    await page.waitForTimeout(2000);
    
    // Now login
    await page.goto('/login');
    await page.fill('[name="username"]', username);
    await page.fill('[name="password"]', password);
    await page.click('button[type="submit"]');
    
    // Should redirect to dashboard
    await page.waitForTimeout(2000);
    const url = page.url();
    expect(url).toContain('/dashboard');
  });

  test('should show error for invalid login', async ({ page }) => {
    await page.goto('/login');
    
    await page.fill('[name="username"]', 'invaliduser');
    await page.fill('[name="password"]', 'wrongpassword');
    await page.click('button[type="submit"]');
    
    // Should show error message
    await page.waitForTimeout(1000);
    const errorVisible = await page.isVisible('.bg-red-50');
    expect(errorVisible).toBe(true);
  });
});

