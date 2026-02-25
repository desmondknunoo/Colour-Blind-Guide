import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:true_match/main.dart';
import 'package:true_match/services/ml_service.dart';

void main() {
  testWidgets('App launches correctly', (WidgetTester tester) async {
    final mlService = MLService();
    await mlService.init();

    await tester.pumpWidget(TrueMatchApp(mlService: mlService));

    // Verify the app title
    expect(find.text('TrueMatch'), findsOneWidget);
  });
}
