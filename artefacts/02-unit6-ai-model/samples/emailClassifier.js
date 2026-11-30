// A basic keyword-based spam classifier (for comparison only)
// Sample provided by the module (Unit 6 formative)

function classifyEmail(email) {
  const spamKeywords = ['win', 'free', 'cash', 'selected', 'prize'];
  const lowerCaseEmail = email.toLowerCase();

  for (let keyword of spamKeywords) {
    if (lowerCaseEmail.includes(keyword)) {
      return 'Spam';
    }
  }
  return 'Not Spam';
}

// Example usage
console.log(classifyEmail('Win a free trip now')); // Output: Spam
console.log(classifyEmail('Lunch meeting at 1 PM?')); // Output: Not Spam
