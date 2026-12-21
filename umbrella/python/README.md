# isidium

A library of interoperable parts with module-swappable seams, harvested from working projects once they survive
real use. Every part presents one face to a composer, so parts can be swapped without disturbing the rest.

**Status: early development.** This release holds the project name while isidium is built in the open at
<https://github.com/take-tempo-public/isidium>. It ships one module:

```sh
pip install isidium
python -m isidium.about
```

`isidium` is a namespace package. The governed store and its siblings are published separately (for example
`isidium-store`) and install beside this distribution.

Licensed under the GNU Affero General Public License, version 3 or later (`AGPL-3.0-or-later`).
