# 🍕 Zomato Food Order System

A Python-based console application that simulates a real-world food ordering system with robust exception handling. Perfect for demonstrating Python's error handling capabilities in production-like scenarios.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Technical Highlights](#technical-highlights)
- [Installation](#installation)
- [Usage Guide](#usage-guide)
- [Exception Handling Examples](#exception-handling-examples)
- [Project Structure](#project-structure)
- [Sample Interaction](#sample-interaction)
- [Learning Outcomes](#learning-outcomes)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This console application simulates a Zomato-like food ordering system, demonstrating professional-grade exception handling in Python. It gracefully manages various edge cases and invalid user inputs using Python's `try-except-else-finally` blocks, ensuring application stability and enhanced user experience.

## ✨ Features

### Core Functionality
- 📱 Interactive menu display with item prices
- 🛒 Multiple item ordering with quantity selection
- 🧾 Automated bill generation with GST calculation (18%)
- 💰 Real-time order total tracking
- 📊 Detailed order summary

### Exception Handling Capabilities
- ✅ **Zero Quantity Handling** - Prevents ordering zero items
- ✅ **Non-numeric Input Validation** - Catches text inputs where numbers are expected
- ✅ **Invalid Menu Selection** - Handles out-of-range item numbers
- ✅ **Empty Order Prevention** - Ensures at least one item is ordered
- ✅ **Negative Quantity Detection** - Rejects negative quantities
- ✅ **Keyboard Interrupt Management** - Graceful exit on Ctrl+C
- ✅ **Generic Exception Catch-all** - Handles unexpected errors

### User Experience
- 💡 Helpful error messages with tips
- 🎨 Clean, formatted console output with emojis
- 🔄 Continuous ordering until user finishes
- 🙏 Always displays thank you message (via `finally` block)
- ⏱️ Simulated system initialization

## 🔧 Technical Highlights

### Exception Handling Constructs Used
```python
try:
    # Risky operation
    validate_user_input()
except ZeroDivisionError:
    # Handle zero quantity
    print("Cannot order zero items!")
except ValueError:
    # Handle non-numeric input
    print("Please enter numbers only!")
except KeyError:
    # Handle invalid menu selection
    print("Item not found in menu!")
except KeyboardInterrupt:
    # Handle Ctrl+C
    print("Order cancelled by user!")
except Exception as e:
    # Handle any other unexpected error
    print(f"Unexpected error: {e}")
else:
    # Executes only if no exception occurred
    print("Item added successfully!")
finally:
    # Always executes
    print("Thank you for using Zomato!")
