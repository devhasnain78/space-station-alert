🛰️ ISS Overhead Notifier
=========================

A Python application that tracks the International Space Station (ISS) and notifies you when it's passing overhead at night. This project demonstrates API integration, datetime handling, and automated notifications.

Features
--------

Fetches real-time ISS position data from an open API and compares it with your current location. Calculates whether the ISS is overhead within a specified visibility range. Checks sunset and sunrise times to ensure optimal viewing conditions (only notifies when it's dark). Sends an email or desktop notification when the ISS is overhead and visible. Runs continuously at set intervals to monitor ISS position throughout the night.
