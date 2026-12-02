---
title: Python for Lab Automation and Instrument Control
slug: lab-automation
description: "Python for the lab: guides to control instruments (DAQ cards, Arduino, cameras), acquire data with threads, store it in HDF5, and build lab software."
template: hub_page
author: Aquiles Carattino
---

Python is an excellent language for automating experiments. It talks to almost any instrument, it has the best tools for analysing data, and you can grow a quick script into a reliable program for the whole lab. This page collects every guide on Python for the Lab, ordered roughly in the way a lab project develops: from talking to a device, to acquiring data without blocking, to storing it, to sharing the code with colleagues.

If you prefer to follow a single, complete project from start to finish, that is what the [Python for the Lab book](/books/) covers. For research groups, there are also [hands-on workshops](/courses/).

## Controlling instruments with Python

Most lab devices communicate through a serial port, USB, or the network. Once you understand the pattern (send a command, read the answer, convert it to useful units), every new device becomes easier.

- [How to program and control an Arduino with Python]({filename}/blog/39_use_arduino_with_python.md): write firmware that behaves like a lab instrument and talk to it with pySerial. A good first project before working with expensive equipment.
- [Building the Python for the Lab DAQ]({filename}/blog/46_building_PFTL_daq.md): an Arduino-based acquisition device with analog inputs and outputs, the companion hardware of the book.
- [Controlling a National Instruments card with Python]({filename}/blog/07_national_instruments_python.rst.md): use a DAQ card from Python instead of LabVIEW.
- [pypylon tutorial: acquiring images from Basler cameras]({filename}/blog/44_basler_cameras.md): exposure, free-run acquisition, grab strategies, triggers and saving movies.
- [How to control a device through the network]({filename}/blog/05_how_to_control_network.rst.md): expose an instrument connected to another computer through a small web server.
- [How to write a driver with Lantz]({filename}/blog/06_introducing_lantz.rst.md): a framework that adds units, validation and logging to your drivers.
- [How to use decorators to validate input]({filename}/blog/01_how_to_use_decorators.rst.md): stop invalid values before they reach the device.
- [The with statement and custom classes]({filename}/blog/16_context_manager.rst.md): open and close instruments safely, even when something fails.

## Acquiring data without blocking: threads, processes and messaging

An experiment often needs to do several things at once: acquire, display, and save. These articles show how to do it without freezing the program.

- [Implementing threads for measurements]({filename}/blog/10_threads_or_processes.rst.md): run an acquisition in the background, plot live data, and choose between threads and processes.
- [Starting and synchronizing threads]({filename}/blog/31_Threads_Part_1.rst.md): locks, events, and stopping threads cleanly.
- [Handling and sharing data between threads]({filename}/blog/32_Threads_Part_2.rst.md): queues, updating a GUI from another thread, and free-threaded Python.
- [Differences of multiprocessing on Windows and Linux]({filename}/blog/tips/04_multiprocessing_windows_linux.md): why code that runs on one system breaks on the other.
- [Using pyZMQ for inter-process communication, part 1]({filename}/blog/25_ZMQ.rst.md) and [part 2]({filename}/blog/26_ZMQ.rst.md): send camera frames between processes and build acquisition pipelines.
- [PyNTA: nanoparticle tracking analysis]({filename}/blog/24_Releasing_PyNTA.rst.md): a complete desktop application built with these tools.

## Building a user interface

- [Step by step guide to building a GUI]({filename}/blog/22_Step_by_step_qt.rst.md): a PyQt interface for a camera, using the model-view-controller pattern.

## Storing experimental data

- [Introduction to storing data in files]({filename}/blog/13_storing_data.rst.md): plain text files with NumPy, columns and metadata.
- [Storing binary data and serializing]({filename}/blog/14_Storing_data_2.rst.md): `np.save`, pickle and JSON.
- [How to use HDF5 files in Python]({filename}/blog/02_HDF5_python.md): large datasets, compression, chunking and metadata with h5py.
- [HDF5 vs SQLite vs NumPy vs Zarr]({filename}/blog/47_choosing_data_format.md): which format to choose for scientific data, and how to combine them.
- [Storing data with SQLite]({filename}/blog/15_Storing_data_3.rst.md): searchable records, and how to combine SQLite with HDF5.
- [Ready-to-publish Matplotlib figures]({filename}/blog/tips/05_matplotlib.md): figure size, DPI and fonts for papers and presentations.

## Turning scripts into lab software

Code that controls an experiment lives for years and is used by people who did not write it. These guides help you organize it.

- [Virtual environments]({filename}/blog/03_Virtual_Environment.rst.md): keep the dependencies of each project separate.
- [Complete guide to imports in Python]({filename}/blog/37_absolute_relative_imports.md): absolute and relative imports, and fixing the most common errors.
- [Packaging a Python project with pyproject.toml and setup.py]({filename}/blog/38_creating_setup_py.md): install your code in any environment.
- [Documenting with Sphinx and Read the Docs]({filename}/blog/11_documenting.rst.md): documentation that the next PhD student will thank you for.
- [Learning (not) to handle exceptions]({filename}/blog/12_handling_exceptions.rst.md): deal with devices that time out or disconnect.

## Learn it all in one project

The [Python for the Lab book](/books/) follows a single project from the first command sent to a device to a complete program with a user interface, written with the best practices discussed above. The [workshops](/courses/) cover the same material in three days, on site, for research groups and companies.
