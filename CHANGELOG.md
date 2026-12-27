# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Temporarily skip SynBioHub unit tests to fix failing builds.
  [449](https://github.com/SynBioDex/pySBOL2/issues/449),
  [451](https://github.com/SynBioDex/pySBOL2/issues/451)
- Constrain `packaging` version to `<26.1` to keep using `NegativeInfinity`.
  [449](https://github.com/SynBioDex/pySBOL2/issues/449),
  [450](https://github.com/SynBioDex/pySBOL2/issues/450)

### Fixed

- Pypy-3.11 automatic build failure with package lxml
  [456](https://github.com/SynBioDex/pySBOL2/issues/456)
- Copying into a new namespace dropped references to objects in other namespaces
  [413](https://github.com/SynBioDex/pySBOL2/issues/413)

## [1.4.1] - 2022-04-14

- Changes were not recorded.

## [1.4.1] - 2022-02-04

- Changes were not recorded.
