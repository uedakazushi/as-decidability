.PHONY: paper verify

paper:
	latexmk

verify:
	python3 -B code/verify_weight_end_descent.py --max-degree 5 --prime 1009
	python3 -B code/verify_weight_feedback.py
	python3 -B code/verify_weight_diagonal.py --max-degree 7 --prime 1009
	python3 -B code/verify_weight_quotient_examples.py
	python3 -B code/verify_four_block_resonances.py
	python3 -B code/verify_orbit_closure_kernel.py
	python3 -B code/verify_closed_boundary_examples.py
	python3 -B code/verify_periodic_bounds.py
	python3 -B code/verify_local_rank.py
	python3 -B code/edge_isomorphism.py
	python3 code/verify_quantum_components.py
	python3 code/verify_resonance_paths.py
	python3 -B code/verify_cyclic_slice.py
	python3 code/verify_prime_period.py
	python3 -B code/verify_color_example.py
	python3 -B code/verify_block_rigidity.py
	python3 -B code/verify_residual_components.py
	python3 -B code/verify_binary_ci.py
	python3 -B code/verify_single_pbw.py
	python3 -B code/count_single_components.py
	python3 code/verify_finite_model.py
	python3 code/verify_sklyanin_identity.py
	python3 code/verify_normal_extensions.py
	python3 code/verify_hypersurface_tor.py
	python3 code/verify_tate_certificate.py
	python3 code/verify_clifford_certificate.py
	python3 code/verify_elliptic_reduction.py
	python3 code/verify_sklyanin_cubic_certificate.py

	python3 code/verify_indexed_klein_certificate.py
	python3 code/verify_klein_family.py
	python3 code/verify_klein_tangent_space.py
	python3 code/verify_klein_euler_derivations.py
	python3 code/verify_klein_euler_derivations.py --period-two
	python3 code/verify_klein_center_obstruction.py
	python3 code/verify_klein_center_obstruction.py --generic
	python3 code/verify_central_base_change.py
	python3 code/verify_klein_normal_pencil.py --geometry-at-two
	python3 code/verify_klein_normal_pencil.py --as-at-two
	python3 code/verify_klein_same_completion_locus.py
	python3 code/verify_klein_bivariate_classification.py
	python3 code/verify_geometric_incidence.py
	python3 code/verify_balanced_curve_certificates.py
	python3 code/verify_sequential_normal_recognition.py
	python3 code/verify_fourfold_normal_lifts.py
	python3 code/verify_fourfold_nonsymmetric_forms.py
	python3 code/verify_fourfold_symmetric_classification.py
	python3 code/verify_fourfold_commutative_forms.py
	python3 code/verify_fourfold_rank_one_isomorphisms.py
	python3 code/verify_fourfold_rank_one_normal_forms.py
	python3 code/verify_ribbon_dual_presentation.py
	python3 code/verify_ribbon_dual_obstruction.py
	python3 code/verify_ribbon_central_cut.py
	python3 code/verify_ribbon_frobenius_center.py
	python3 code/verify_ribbon_nonzero_center.py
	python3 code/verify_ribbon_nonzero_cut.py
	python3 code/verify_clifford_flag_recognition.py
	python3 code/verify_commutative_ci.py
	python3 code/verify_indexed_hyperplane.py
	python3 code/verify_unbalanced_cycle_obstructions.py
	python3 code/verify_klein_bivariate_boundary.py
	python3 code/verify_klein_bivariate_open.py
	python3 code/verify_euler_center_obstruction.py
	python3 code/verify_klein_boundary.py
	python3 code/verify_klein_collision_period.py
	python3 code/verify_klein_first_order.py
	python3 code/verify_klein_obstruction_cycles.py
	python3 code/verify_klein_obstruction_growth.py
	python3 code/verify_klein_free_corner.py
	python3 code/verify_klein_rank_locus.py
	python3 code/verify_klein_early_obstruction.py
	python3 code/verify_klein_boundary_invariants.py
	python3 code/verify_klein_flatness.py
	python3 code/verify_klein_parameter_invariants.py
	python3 code/verify_klein_full_center.py
	python3 code/verify_klein_center_structure.py
	python3 code/verify_klein_generic_center_structure.py --certificate-json build/klein-generic-center-structure-certificate.json
	python3 code/verify_klein_locus_cover.py --generic-certificate build/klein-generic-center-structure-certificate.json
	python3 code/verify_klein_as_charts.py --certificate-json build/klein-as-chart-certificate.json
	python3 code/verify_klein_as_locus.py --chart-certificate build/klein-as-chart-certificate.json --certificate-json build/klein-as-locus-certificate.json
