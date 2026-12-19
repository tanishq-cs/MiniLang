# MiniLang

**A programming language designed and implemented from the ground up.**

## Overview

MiniLang is an experimental, general-purpose interpreted programming language built to explore the principles, architecture and engineering behind programming languages.

Designed with its own syntax, vocabulary and execution rules, MiniLang aims to provide a distinctive yet readable programming experience. Its implementation involves building the complete pipeline that transforms human-readable source code into executable instructions.

Rather than relying on an existing language framework to do the heavy lifting, the project focuses on understanding and implementing the fundamental components that make a programming language work.

## Motivation

Programming languages are tools we use every day, but their internal workings are often abstracted away from the programmer.

MiniLang is an attempt to explore what lies beneath that abstraction.

The motivation behind this project is to move beyond simply writing programs and understand how the languages used to write them are designed, structured and executed.

It is an opportunity to investigate concepts such as lexical analysis, parsing, syntax trees, interpretation, runtime environments and language semantics while building a functional system from scratch.

Ultimately, the goal is not just to use a programming language, but to understand the engineering that makes one possible.

## Vision & Design Philosophy

MiniLang is built around a few core principles:

- **Originality:** Develop an independent syntax and vocabulary rather than simply recreating the conventions of existing languages.
- **Clarity:** Keep programs readable and language rules consistent.
- **Expressiveness:** Make syntax meaningful, intuitive and enjoyable to work with.
- **Simplicity:** Avoid unnecessary complexity without compromising functionality.
- **Extensibility:** Establish a complete, well-defined foundation that can evolve through future versions.

The intention is to create a language with its own identity while retaining the structure and reliability expected of a practical programming language.

## Language Design

MiniLang will have its own vocabulary and syntax, with a combination of familiar programming concepts and independently designed language constructs.

Some current syntax proposals include:

| Construct | Keyword / Syntax |
|---|---|
| Variable declaration | `mint` |
| Output | `spill` |
| Conditional | `judge` |
| Alternative branch | `otherwise` |
| Loop | `cycle` |
| Function | `recipe` |
| Return value | `serve` |

Conventional mathematical symbols and English logical operators will be retained for familiarity.

The language specification is still evolving, and these choices may change as implementation progresses.

## Core Features

The initial version aims to support:

- Variables and reassignment
- Fundamental data types
- Arithmetic and logical expressions
- Conditional statements
- Loops and flow control
- User-defined functions
- Parameters and return values
- Variable scope and runtime environments
- Interactive execution through a REPL
- Meaningful syntax and runtime errors

## Architecture

MiniLang will be implemented using a modular interpreter architecture.

Its execution pipeline will consist of:

1. **Lexer:** Converts source code into a sequence of meaningful tokens.
2. **Parser:** Analyses the tokens according to the language grammar.
3. **Abstract Syntax Tree (AST):** Represents the program as a structured tree.
4. **Interpreter:** Evaluates the syntax tree and executes instructions.
5. **Runtime Environment:** Manages variables, scopes, functions and execution state.

Each component will be developed and tested independently before being integrated into the complete interpreter.

## Technology Stack

- **Implementation:** Python
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub
- **Testing:** Python testing tools

## Development Roadmap

Development will follow an iterative approach:

1. Project setup and architectural foundations
2. Token system and lexical analysis
3. Parser and AST construction
4. Expression evaluation and interpretation
5. Variables, environments and scope management
6. Control flow and function execution
7. Runtime error handling and diagnostics
8. REPL and source-file execution
9. Testing, debugging and refinement
10. Documentation and v1.0 release

Language design decisions will continue to evolve alongside implementation.

## Project Goals

The primary objective is to deliver a functional MiniLang v1.0 interpreter capable of executing meaningful programs.

The project also aims to demonstrate practical understanding of:

- Programming language design
- Data structures and tree-based representations
- Lexical analysis and parsing
- Recursion and expression evaluation
- Runtime systems and execution models
- Modular software architecture
- Testing and debugging

## Future Possibilities

Version 1.0 will establish the core language and its interpreter.

Future development may explore:

- Arrays and collections
- Custom data structures
- Modules and imports
- File handling
- Additional language constructs
- Improved runtime performance
- Bytecode generation and a virtual machine

These possibilities will be considered after the initial interpreter is complete.

## Current Status

**Development stage:** Initial design and project setup.

MiniLang is currently in its early development stage. Its architecture and core language features are being established before implementation progresses through the lexer, parser and interpreter.

---

*MiniLang — exploring the machinery behind programming languages, one component at a time.*
