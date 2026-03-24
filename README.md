_This project has been created as part of the 42 curriculum by gbitar_

## Overview
This project focuses on building **resilient data pipelines for smart agriculture** using Python.

It demonstrates how to handle **sensor data validation, error handling, and fault tolerance** in a garden monitoring system.  
Key concepts include **exception handling, custom errors, data validation, and resource cleanup**.

## Objectives
- Validate and process agricultural sensor data
- Handle different types of runtime errors safely
- Design robust systems that do not crash
- Implement custom exceptions for domain-specific problems
- Ensure proper cleanup using `finally`

## Exercises Summary

**Exercise 0: Agricultural Data Validation**  
Convert temperature input from string to integer. Handle invalid inputs and ensure the program does not crash.

**Exercise 1: Agricultural Data Validation Pipeline**  
Extend validation by checking temperature ranges (0°C to 40°C). Raise exceptions for extreme values and handle them in tests.

**Exercise 2: Different Types of Problems**  
Demonstrate various built-in Python exceptions (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) and how to catch them individually and together.

**Exercise 3: Making Your Own Error Types**  
Create custom exceptions (GardenError, PlantError, WaterError) using inheritance. Raise and catch them appropriately.

**Exercise 4: Finally Block – Always Clean Up**  
Simulate a watering system using try/except/finally. Ensure cleanup always happens, even when errors occur.
