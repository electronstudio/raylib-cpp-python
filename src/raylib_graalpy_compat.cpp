#include <Python.h>

extern "C" PyObject* __wrap_PyDescr_NewMethod(PyTypeObject*, PyMethodDef*) {
    return nullptr;
}
