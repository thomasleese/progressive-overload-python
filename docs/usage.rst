Usage
=====

``progressive_overload`` function
---------------------------------

.. code-block:: python

   from progressive_overload import progressive_overload

   suggested_sets = progressive_overload(
       minimum_weight,
       minimum_volume,
       maximum_reps,
       weight_increment,
       len(example_sets),
   )
