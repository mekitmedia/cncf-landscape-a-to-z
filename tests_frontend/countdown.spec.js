// @ts-check
const fs = require('fs');
const path = require('path');
const { test, expect } = require('@playwright/test');

function readNextRotationDate() {
  const rotationPath = path.resolve(__dirname, '../data/rotation.yaml');
  const content = fs.readFileSync(rotationPath, 'utf-8');
  const match = content.match(/^next_rotation_date:\s*['"]?(\d{4}-\d{2}-\d{2})['"]?\s*$/m);
  if (!match) {
    throw new Error('Could not find next_rotation_date in data/rotation.yaml');
  }
  return `${match[1]}T00:00:00Z`;
}

test.describe('Countdown clock boundary behavior', () => {
  test('counts down accurately to the hardcoded UTC unlock boundary', async ({ page }) => {
    const unlockAtIso = readNextRotationDate();
    const unlockMs = Date.parse(unlockAtIso);
    const offsetMs = (((2 * 24 + 3) * 60 + 4) * 60 + 5) * 1000;

    await page.clock.setFixedTime(new Date(unlockMs - offsetMs));
    await page.goto('/');

    const countdown = page.locator('#countdown');
    const status = page.locator('#countdown-status');

    await expect(countdown).toHaveAttribute('data-unlock-at', unlockAtIso);
    await expect(countdown).toHaveText('2d 3h 4m 5s');
    await expect(status).toHaveText(/Time remaining until '[A-Z]' unlock/);
  });

  test('stays pinned at zero with shipping message after boundary passes', async ({ page }) => {
    const unlockAtIso = readNextRotationDate();
    const unlockMs = Date.parse(unlockAtIso);
    const fiveDaysMs = 5 * 24 * 60 * 60 * 1000;

    await page.clock.setFixedTime(new Date(unlockMs + fiveDaysMs));
    await page.goto('/');

    const countdown = page.locator('#countdown');
    const status = page.locator('#countdown-status');

    await expect(countdown).toHaveAttribute('data-unlock-at', unlockAtIso);
    await expect(countdown).toHaveText('0d 0h 0m 0s');
    await expect(status).toHaveText('Next letter shipping soon');
  });
});
