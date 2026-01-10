---
name: skeleton-loader-builder
description: Create skeleton loading states. Use when the user needs to add loading placeholders, improve perceived performance, or create content loading states.
---

# Skeleton Loader Builder

Create skeleton loading states for better UX.

## Basic Skeleton Components

```tsx
interface SkeletonProps {
  className?: string;
  width?: string | number;
  height?: string | number;
}

function Skeleton({ className = '', width, height }: SkeletonProps) {
  return (
    <div
      className={`animate-pulse bg-gray-200 rounded ${className}`}
      style={{ width, height }}
    />
  );
}

// Specific variants
function SkeletonText({ lines = 1, className = '' }: { lines?: number; className?: string }) {
  return (
    <div className={`space-y-2 ${className}`}>
      {Array.from({ length: lines }).map((_, i) => (
        <Skeleton
          key={i}
          className="h-4"
          width={i === lines - 1 ? '80%' : '100%'}
        />
      ))}
    </div>
  );
}

function SkeletonAvatar({ size = 40 }: { size?: number }) {
  return <Skeleton className="rounded-full" width={size} height={size} />;
}

function SkeletonImage({ aspectRatio = '16/9' }: { aspectRatio?: string }) {
  return <Skeleton className="w-full" style={{ aspectRatio }} />;
}
```

## Card Skeleton

```tsx
function CardSkeleton() {
  return (
    <div className="bg-white rounded-xl shadow p-4 space-y-4">
      {/* Image */}
      <SkeletonImage aspectRatio="16/9" />

      {/* Content */}
      <div className="space-y-3">
        <Skeleton className="h-6 w-3/4" />
        <SkeletonText lines={2} />
      </div>

      {/* Footer */}
      <div className="flex items-center justify-between pt-2">
        <div className="flex items-center gap-2">
          <SkeletonAvatar size={32} />
          <Skeleton className="h-4 w-24" />
        </div>
        <Skeleton className="h-8 w-20 rounded-lg" />
      </div>
    </div>
  );
}

// Grid of skeletons
function CardsLoading({ count = 6 }: { count?: number }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {Array.from({ length: count }).map((_, i) => (
        <CardSkeleton key={i} />
      ))}
    </div>
  );
}
```

## List Skeleton

```tsx
function ListItemSkeleton() {
  return (
    <div className="flex items-center gap-4 p-4 border-b">
      <SkeletonAvatar size={48} />
      <div className="flex-1 space-y-2">
        <Skeleton className="h-4 w-1/3" />
        <Skeleton className="h-3 w-2/3" />
      </div>
      <Skeleton className="h-8 w-16 rounded" />
    </div>
  );
}

function ListSkeleton({ count = 5 }: { count?: number }) {
  return (
    <div className="bg-white rounded-lg shadow divide-y">
      {Array.from({ length: count }).map((_, i) => (
        <ListItemSkeleton key={i} />
      ))}
    </div>
  );
}
```

## CSS Animation

```css
@keyframes shimmer {
  0% {
    background-position: -200% 0;
  }
  100% {
    background-position: 200% 0;
  }
}

.skeleton {
  background: linear-gradient(
    90deg,
    #f0f0f0 25%,
    #e0e0e0 50%,
    #f0f0f0 75%
  );
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
```

## With Data Loading

```tsx
function UserProfile({ userId }: { userId: string }) {
  const { data: user, isLoading } = useQuery(['user', userId], fetchUser);

  if (isLoading) {
    return <ProfileSkeleton />;
  }

  return (
    <div>
      <img src={user.avatar} alt={user.name} />
      <h1>{user.name}</h1>
      <p>{user.bio}</p>
    </div>
  );
}
```
