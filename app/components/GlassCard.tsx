import React from 'react';
import { View, ViewProps, StyleProp, ViewStyle } from 'react-native';

interface GlassCardProps extends ViewProps {
  children?: React.ReactNode;
  className?: string; // For NativeWind
  style?: StyleProp<ViewStyle>;
}

export function GlassCard({ children, style, className, ...props }: GlassCardProps) {
  return (
    <View 
      className={`bg-surface/80 rounded-2xl p-4 mb-4 border border-white/10 shadow-lg ${className || ''}`}
      style={style}
      {...props}
    >
      {children}
    </View>
  );
}
